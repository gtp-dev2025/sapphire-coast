<?php
require __DIR__ . '/inc/functions.php';
$active = 'eat-and-drink.php';
$page_title = 'Eat & Drink · New cafes and restaurants on the Sapphire Coast · ' . SITE_NAME;
$page_desc = 'New and favourite cafes, restaurants, bars and pubs from Bermagui to Eden, checked twice a week.';
$list = places('eat');
include __DIR__ . '/inc/header.php';
?>
  <main id="main">
    <section class="page-intro wrap wrap--narrow">
      <h1>Eat <strong>&amp; drink</strong></h1>
      <p>Oysters straight off the lease in Merimbula, dumplings in Eden, a reopened country pub in Bemboka and a wharf cafe in Tathra. New openings sit at the top, marked <span class="badge badge--inline">New</span>.</p>
    </section>
    <section class="wrap section section--tight">
      <?php render_filters($list); ?>
      <div class="grid" data-filterable><?php foreach ($list as $p) render_card($p); ?></div>
      <p class="empty" hidden>Nothing listed for that area yet.</p>
    </section>
  </main>
<?php include __DIR__ . '/inc/footer.php';
