<?php
/**
 * Montessori Erding – Hand in Hand
 */

add_action( 'wp_enqueue_scripts', function () {
	$version = wp_get_theme()->get( 'Version' );
	wp_enqueue_style( 'montessori-hand-in-hand', get_stylesheet_uri(), array(), $version );
	wp_enqueue_script( 'montessori-hand-in-hand', get_theme_file_uri( 'assets/theme.js' ), array(), $version, array( 'in_footer' => true ) );
} );

add_filter( 'body_class', function ( $classes ) {
	if ( ! is_front_page() ) {
		$classes[] = 'sub';
	}
	if ( is_page() ) {
		$classes[] = 'p-' . get_post_field( 'post_name', get_queried_object_id() );
	}
	return $classes;
} );

add_action( 'after_setup_theme', function () {
	add_editor_style( 'style.css' );
} );

add_action( 'init', function () {
	register_block_pattern_category( 'montessori', array( 'label' => 'Montessori Erding' ) );
} );
