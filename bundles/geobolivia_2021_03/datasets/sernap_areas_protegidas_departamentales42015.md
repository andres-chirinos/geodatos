---
type: "Dataset"
title: "Áreas Protegidas Departamentales de Bolivia, 2015"
description: "Muestra la distribución geográfica del conjunto de áreas protegidas a nivel departamental, que constituyen áreas naturales sin o con poca intervención humana, dedicadas a la protección y mantenimiento de la biodiversidad, recursos naturales y rasgos culturales, declaradas bajo protección del Estado…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_sernap.areas_protegidas_departamentales42015"
    title: "Ítem archivado en Archive.org (geobolivia_sernap.areas_protegidas_departamentales42015)"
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
      es: "Áreas Protegidas Departamentales de Bolivia, 2015"
    alt_label:
      - "sernap:areas_protegidas_departamentales42015"
      - "geobolivia_sernap.areas_protegidas_departamentales42015"
  distributions:
    - ref: "https://archive.org/download/geobolivia_sernap.areas_protegidas_departamentales42015/sernap:areas_protegidas_departamentales42015.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 357571
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Áreas Protegidas Departamentales de Bolivia, 2015

Muestra la distribución geográfica del conjunto de áreas protegidas a nivel departamental, que constituyen áreas naturales sin o con poca intervención humana, dedicadas a la protección y mantenimiento de la biodiversidad, recursos naturales y rasgos culturales, declaradas bajo protección del Estado por norma, que a su vez forman parte del Sistema Nacional de Áreas Protegidas y son administradas por los gobiernos departamentales. Actualizados al 28 de abril de 2015 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `sernap:areas_protegidas_departamentales42015`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_sernap.areas_protegidas_departamentales42015`](https://archive.org/details/geobolivia_sernap.areas_protegidas_departamentales42015)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_sernap.areas_protegidas_departamentales42015) (`https://archive.org/details/geobolivia_sernap.areas_protegidas_departamentales42015`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
