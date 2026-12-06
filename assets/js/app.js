$(function () {
    const $grid = $("#story-grid");
    const $search = $("#story-search");
    const $genre = $("#genre-filter");
    const $status = $("#results-status");
    const $empty = $("#empty-state");
    let stories = [];

    function renderStories() {
        const query = $search.val().trim().toLocaleLowerCase("pt-BR");
        const selectedGenre = $genre.val();
        const visibleStories = stories.filter(function (story) {
            const matchesQuery = (story.title + " " + story.genre + " " + story.excerpt).toLocaleLowerCase("pt-BR").includes(query);
            const matchesGenre = selectedGenre === "all" || story.genre === selectedGenre;
            return matchesQuery && matchesGenre;
        });

        $grid.empty();
        visibleStories.forEach(function (story) {
            const $column = $("<div>").addClass("col-md-6 col-xl-4");
            const $card = $("<article>").addClass("story-card");
            const $image = $("<div>").addClass("story-card-image");
            const $img = $("<img>").attr({ src: story.image, alt: story.imageAlt, loading: "lazy" });
            const $body = $("<div>").addClass("story-card-body");
            const $kicker = $("<div>").addClass("story-card-kicker");
            const $genreTag = $("<span>").text(story.genre);
            const $readTime = $("<span>").text(story.readTime);
            const $title = $("<h3>").text(story.title);
            const $excerpt = $("<p>").text(story.excerpt);
            const $button = $("<button>").attr("type", "button").addClass("story-read").text("Ler história ");

            $button.append($("<span>").attr("aria-hidden", "true").text("→"));
            $button.on("click", function () { openStory(story); });
            $kicker.append($genreTag, $readTime);
            $image.append($img);
            $body.append($kicker, $title, $excerpt, $button);
            $card.append($image, $body);
            $column.append($card);
            $grid.append($column);
        });

        $status.text(visibleStories.length + (visibleStories.length === 1 ? " história" : " histórias"));
        $empty.toggleClass("d-none", visibleStories.length > 0);
    }

    function openStory(story) {
        $("#modal-genre").text(story.genre);
        $("#story-modal-title").text(story.title);
        $("#modal-meta").text("Por " + story.author + " · " + story.readTime + " de leitura");
        $("#modal-story-text").text(story.fullText);
        bootstrap.Modal.getOrCreateInstance(document.getElementById("story-modal")).show();
    }

    $search.on("input", renderStories);
    $genre.on("change", renderStories);
    $("#current-year").text(new Date().getFullYear());

    $.ajax({ url: "data/stories.json", dataType: "json" })
        .done(function (data) {
            stories = data;
            renderStories();
        })
        .fail(function () {
            $status.text("Não foi possível carregar as histórias.");
            $empty.removeClass("d-none").text("Inicie um servidor local para carregar a biblioteca.");
        });
});