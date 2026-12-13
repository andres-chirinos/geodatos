---
type: "Dataset"
title: "Plan Director Cuenca Río Bermejo - Presas_ Bolivia"
description: "El mapa muestra la localización de las 5 presas en la Cuenca del Río Bermejo ubicado en el departamento de Tarija, los usos son: Ambiental, Conservación y principal para Riego, la presa es una estructura que se emplaza en una corriente de agua para embalsarla y/o desviarla para su posterior aprovec…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_presa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_presa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_presa/metadata.json"
    title: "Metadatos de geonode:cbermejo_presa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_presa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Bermejo - Presas_ Bolivia"
    alt_label:
      - "geonode:cbermejo_presa"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_presa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_presa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4419
      sha256: "909a80c35f9631697911eb239aae8f8ea5e9b4a6d3d4865221252676682b7d91"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_presa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2720
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_presa/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19690
      sha256: "04f46228816d804676bf94093607e3920790fcef774d773831973c9328d0c71f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_presa/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_presa/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_presa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.746261, -21.89521, -64.540182, -21.367131]
---

# Plan Director Cuenca Río Bermejo - Presas_ Bolivia

El mapa muestra la localización de las 5 presas en la Cuenca del Río Bermejo ubicado en el departamento de Tarija, los usos son: Ambiental, Conservación y principal para Riego, la presa es una estructura que se emplaza en una corriente de agua para embalsarla y/o desviarla para su posterior aprovechamiento o para proteger una zona de sus efectos dañinos. Dato obtenido del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2016, a escala 1:250.000

## Ficha técnica

- **Capa original:** `geonode:cbermejo_presa`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_presa`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_presa)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-64.746261, -21.89521, -64.540182, -21.367131]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_presa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_presa) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_presa`).
[^metadata]: Metadatos de geonode:cbermejo_presa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_presa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_presa/datapackage.json`).
