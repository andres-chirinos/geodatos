---
type: "Dataset"
title: "Mapa de zonas afectadas por inundaciones en Bolivia 2014"
description: "Área de Bolivia afecta por la inundación 2014 (periodo enero a abril), identificada en base a imágenes MODIS Terra-Aqua y LANDSAT 8, SUNIT"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mddryt.Inundacion2014enero_abril"
    title: "Ítem archivado en Archive.org (geobolivia_mddryt.Inundacion2014enero_abril)"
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
      es: "Mapa de zonas afectadas por inundaciones en Bolivia 2014"
    alt_label:
      - "mddryt:Inundacion2014enero_abril"
      - "geobolivia_mddryt.Inundacion2014enero_abril"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mddryt.Inundacion2014enero_abril/mddryt:Inundacion2014enero_abril.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 61658767
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de zonas afectadas por inundaciones en Bolivia 2014

Área de Bolivia afecta por la inundación 2014 (periodo enero a abril), identificada en base a imágenes MODIS Terra-Aqua y LANDSAT 8, SUNIT

## Ficha técnica

- **Capa original:** `mddryt:Inundacion2014enero_abril`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mddryt.Inundacion2014enero_abril`](https://archive.org/details/geobolivia_mddryt.Inundacion2014enero_abril)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mddryt.Inundacion2014enero_abril) (`https://archive.org/details/geobolivia_mddryt.Inundacion2014enero_abril`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
