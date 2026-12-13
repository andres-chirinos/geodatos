---
type: "Dataset"
title: "Área Protegida \"La Víbora\" D-5 - GAM Oruro"
description: "Información Geográfica del Área Protegida \"La Víbora\" D-5 creada a través de la Ley Municipal Nº 004/2013 de fecha 21 de diciembre 2013. Con el fin de garantizar su conservación, sus particularidades y riquezas medioambientales, culturales y centros turísticos, objetos de ritos, ceremonias andinas…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_la_vibora"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_la_vibora)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_la_vibora/metadata.json"
    title: "Metadatos de geonode:mmaya_la_vibora en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_la_vibora/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Protegida \"La Víbora\" D-5 - GAM Oruro"
    alt_label:
      - "geonode:mmaya_la_vibora"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_la_vibora"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_la_vibora/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3133
      sha256: "cb81d4d7ac1920c3fd325f58110f4217fefef9b3b528442ef0e6e3da032432a5"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_la_vibora/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1684
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_la_vibora/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17501
      sha256: "02b24d1f45d3209308c493fdd61bf2c2c608df11cb61b41315d2963e6ac26ff6"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_la_vibora/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_la_vibora/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_la_vibora/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.14515, -18.022348, -67.136914, -17.978752]
---

# Área Protegida "La Víbora" D-5 - GAM Oruro

Información Geográfica del Área Protegida "La Víbora" D-5 creada a través de la Ley Municipal Nº 004/2013 de fecha 21 de diciembre 2013. Con el fin de garantizar su conservación, sus particularidades y riquezas medioambientales, culturales y centros turísticos, objetos de ritos, ceremonias andinas y religiosas.

## Ficha técnica

- **Capa original:** `geonode:mmaya_la_vibora`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_la_vibora`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_la_vibora)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.14515, -18.022348, -67.136914, -17.978752]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_la_vibora/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_la_vibora) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_la_vibora`).
[^metadata]: Metadatos de geonode:mmaya_la_vibora en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_la_vibora/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_la_vibora/datapackage.json`).
