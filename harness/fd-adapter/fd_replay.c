/* fd_replay: runs one sBPF v3 case on Firedancer's VM (vendor/firedancer at the pin in PINS), for the
   P0-07 differential replay. Built against Firedancer's own objects with the compile and link
   commands of its test_vm_instr (harness/fd-adapter/build.sh); the setup follows that test's
   run_input (Firedancer, Apache-2.0: src/flamenco/vm/test_vm_instr.c), with the program, compute
   units, registers and input region taken from the arguments.

     fd_replay TEXT HEADER RODATA STACK HEAP INPUT       (hex; the same arguments as svm_run)

   Firedancer's model differs from the generic one, so only part of a case carries over:
     - rodata is the program text itself (RODATA is ignored; replay.py checks it equals TEXT);
     - the stack and heap are Firedancer's own (STACK and HEAP must be empty: replay.py only
       sends cases that never address them);
     - the input region is INPUT at 0x400000000, writable (the header's input flag must be 1);
     - compute units are unsigned (cu must be below 2^63).
   Prints one line:  `vfy <rc>`  when fd_vm_validate rejects the text (exit 3), otherwise
   `<rc> <hex>` with rc the fd_vm_exec_notrace result, and hex = cu, pc, r0..r10 (8 bytes each,
   little-endian) then the input bytes after the run. Exit 1 on bad arguments. */

#include "../../vendor/firedancer/src/flamenco/vm/fd_vm.h"
#include "../../vendor/firedancer/src/flamenco/vm/fd_vm_private.h"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int
hexval( char c ) {
  if( c>='0' && c<='9' ) return c-'0';
  if( c>='a' && c<='f' ) return c-'a'+10;
  return -1;
}

static uchar *
unhex( char const * s, ulong * sz ) {
  ulong n = strlen( s );
  if( n & 1UL ) return NULL;
  uchar * out = malloc( n/2UL + 1UL );
  if( !out ) return NULL;
  for( ulong i=0UL; i<n/2UL; i++ ) {
    int a = hexval( s[2UL*i] ), b = hexval( s[2UL*i+1UL] );
    if( a<0 || b<0 ) { free( out ); return NULL; }
    out[i] = (uchar)(a*16 + b);
  }
  *sz = n/2UL;
  return out;
}

static ulong
word( uchar const * b ) {
  ulong v = 0UL;
  for( ulong i=0UL; i<8UL; i++ ) v |= ((ulong)b[i]) << (8UL*i);
  return v;
}

static void
put( ulong v ) {
  for( ulong i=0UL; i<8UL; i++ ) printf( "%02x", (uint)((v >> (8UL*i)) & 0xffUL) );
}

int
main( int     argc,
      char ** argv ) {
  if( argc!=7 ) { fprintf( stderr, "usage: fd_replay TEXT HEADER RODATA STACK HEAP INPUT (hex)\n" ); return 1; }
  ulong text_sz, h_sz, ro_sz, st_sz, hp_sz, in_sz;
  uchar * text = unhex( argv[1], &text_sz );
  uchar * h    = unhex( argv[2], &h_sz    );
  uchar * ro   = unhex( argv[3], &ro_sz   );
  uchar * st   = unhex( argv[4], &st_sz   );
  uchar * hp   = unhex( argv[5], &hp_sz   );
  uchar * in   = unhex( argv[6], &in_sz   );
  if( !text || !h || !ro || !st || !hp || !in || h_sz!=140UL ) { fprintf( stderr, "bad arguments\n" ); return 1; }
  ulong cu = word( h );
  if( text_sz==0UL || text_sz%8UL || st_sz || hp_sz || h[139]!=1 || (cu>>63) ) {
    fprintf( stderr, "case outside the adapter's model\n" ); return 1;
  }
  ulong text_cnt = text_sz/8UL;
  ulong * words = aligned_alloc( 8UL, text_sz );
  memcpy( words, text, text_sz );

  uchar * input_copy = malloc( in_sz ? in_sz : 1UL );
  if( in_sz ) memcpy( input_copy, in, in_sz );
  fd_vm_input_region_t input_region[1] = {{
    .vaddr_offset           = 0UL,
    .haddr                  = (ulong)input_copy,
    .region_sz              = (uint)in_sz,
    .address_space_reserved = in_sz,
    .is_writable            = 1U,
  }};

  fd_sbpf_syscalls_t * syscalls = fd_sbpf_syscalls_join( fd_sbpf_syscalls_new(
      aligned_alloc( fd_sbpf_syscalls_align(), fd_sbpf_syscalls_footprint() ) ) );

  static fd_vm_t _vm[1];
  fd_vm_t * vm = fd_vm_join( fd_vm_new( _vm ) );
  int vm_ok = !!fd_vm_init( vm, NULL, 0UL, cu, (uchar const *)words, text_sz, words, text_cnt, 0UL, text_sz,
                            word( h+8 ), NULL, FD_SBPF_V3, syscalls, NULL, NULL, input_region, 1U, NULL,
                            0, 0, 0, 0, 0, 0UL );
  if( !vm_ok ) { fprintf( stderr, "fd_vm_init failed\n" ); return 1; }
  for( ulong i=0UL; i<11UL; i++ ) vm->reg[i] = word( h + 16UL + 8UL*i );

  int vrc = fd_vm_validate( vm );
  if( vrc!=FD_VM_SUCCESS ) { printf( "vfy %d\n", vrc ); return 3; }
  int rc = fd_vm_exec_notrace( vm );
  printf( "%d ", rc );
  put( vm->cu ); put( vm->pc );
  for( ulong i=0UL; i<11UL; i++ ) put( vm->reg[i] );
  for( ulong i=0UL; i<in_sz; i++ ) printf( "%02x", (uint)input_copy[i] );
  printf( "\n" );
  return 0;
}
