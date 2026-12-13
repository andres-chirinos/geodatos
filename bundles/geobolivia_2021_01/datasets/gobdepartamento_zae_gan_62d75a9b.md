---
type: "Dataset"
title: "La Paz, Altiplano - Especies ganaderas recomendadas"
description: "Zonificacion Agroecologica y Socioeconomica de la Cuenca del Altiplano del Departamento de La Paz - Mapa de especies ganaderas recomendadas para aquellas subcategorías de uso recomendadas de la Zonificación Agroecológica y Socioeconómica que incluyen un componente ganadero."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/GobDepartamento.ZAE_GAN"
    title: "Ítem archivado en Archive.org (GobDepartamento.ZAE_GAN)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv"
    title: "Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv)"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2021-04-28T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "La Paz, Altiplano - Especies ganaderas recomendadas"
    alt_label:
      - "GobDepartamento:ZAE_GAN"
      - "GobDepartamento.ZAE_GAN"
  distributions:
    - ref: "https://archive.org/download/GobDepartamento.ZAE_GAN/GobDepartamento:ZAE_GAN.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 990813
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# La Paz, Altiplano - Especies ganaderas recomendadas

Zonificacion Agroecologica y Socioeconomica de la Cuenca del Altiplano del Departamento de La Paz - Mapa de especies ganaderas recomendadas para aquellas subcategorías de uso recomendadas de la Zonificación Agroecológica y Socioeconómica que incluyen un componente ganadero.

## Ficha técnica

- **Capa original:** `GobDepartamento:ZAE_GAN`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`GobDepartamento.ZAE_GAN`](https://archive.org/details/GobDepartamento.ZAE_GAN)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (GobDepartamento.ZAE_GAN) (`https://archive.org/details/GobDepartamento.ZAE_GAN`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
