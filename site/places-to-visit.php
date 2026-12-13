<?php
require __DIR__ . '/inc/functions.php';
$active = 'places-to-visit.php';
$page_title = 'Places to Visit · Sapphire Coast · ' . SITE_NAME;
$page_desc = 'Coastal walks, national parks, mountain bike trails, wildlife and history from Bermagui to Eden.';
$list = places('visit');
include __DIR__ . '/inc/header.php';
?>
  <main id="main">
    <section class="page-intro wrap wrap--narrow">
      <h1>Places <strong>to visit</strong></h1>
      <p>The Light to Light Walk, Gravity Eden's trails, Old Tom at the Killer Whale Museum and the old wharf at Tathra. Opening times and park conditions change, so check before you go.</p>
    </section>
    <section class="wrap section section--tight">
      <?php render_filters($list); ?>
      <div class="grid" data-filterable><?php foreach ($list as $p) render_card($p); ?></div>
      <p class="empty" hidden>Nothing listed for that area yet.</p>
    </section>
  </main>
<?php include __DIR__ . '/inc/footer.php';
