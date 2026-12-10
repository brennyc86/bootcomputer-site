<?php
// Uitvoeren met: wp eval-file toepassen.php  (in de map met de .html/.json-bestanden)
$dir = getenv('BC_DIR');
$lees = function ($f) use ($dir) { return file_get_contents($dir . '/' . $f); };

// 1. Globale stijlen (Weergave > Editor > Stijlen)
$gs = WP_Theme_JSON_Resolver::get_user_data_from_wp_global_styles(wp_get_theme(), true);
$r = wp_update_post(['ID' => $gs['ID'], 'post_content' => wp_slash($lees('global-styles.json'))], true);
wp_set_object_terms($gs['ID'], 'ipsum', 'wp_theme');
echo "globale stijlen: " . (is_wp_error($r) ? $r->get_error_message() : $r) . "\n";

// 2. Oude losse Extra CSS (Customizer) leeg: regel zit nu in de globale stijlen / template zonder titel
wp_update_custom_css_post('', ['stylesheet' => 'ipsum']);

// 3. Menu
$r = wp_update_post(['ID' => 4, 'post_content' => wp_slash($lees('nav.html'))], true);
echo "menu: " . (is_wp_error($r) ? $r->get_error_message() : $r) . "\n";

// 4. Kop en voet (Weergave > Editor > Patronen > Template-onderdelen)
foreach (['header' => 'Header', 'footer' => 'Footer'] as $slug => $titel) {
  $bestaand = get_posts(['post_type' => 'wp_template_part', 'name' => $slug, 'post_status' => 'any', 'numberposts' => 1,
    'tax_query' => [['taxonomy' => 'wp_theme', 'field' => 'name', 'terms' => 'ipsum']]]);
  $data = ['post_type' => 'wp_template_part', 'post_name' => $slug, 'post_title' => $titel, 'post_status' => 'publish',
           'post_content' => wp_slash($lees($slug . '.html'))];
  if ($bestaand) { $data['ID'] = $bestaand[0]->ID; $id = wp_update_post($data, true); }
  else { $id = wp_insert_post($data, true); }
  if (!is_wp_error($id)) { wp_set_object_terms($id, 'ipsum', 'wp_theme'); wp_set_object_terms($id, $slug, 'wp_template_part_area'); }
  echo "$slug: " . (is_wp_error($id) ? $id->get_error_message() : $id) . "\n";
}

// 5. Homepage
$r = wp_update_post(['ID' => 9, 'post_content' => wp_slash($lees('home.html'))], true);
update_post_meta(9, '_wp_page_template', 'page-no-title');
echo "home: " . (is_wp_error($r) ? $r->get_error_message() : $r) . "\n";

// 6. Ondertitel en logo
update_option('blogdescription', 'Open boordcomputer voor je boot');
update_option('site_logo', 27);
if (function_exists('wp_clean_theme_json_cache')) wp_clean_theme_json_cache();
echo "klaar\n";
