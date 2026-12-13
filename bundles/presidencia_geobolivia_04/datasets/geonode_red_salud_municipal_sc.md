---
type: "Dataset"
title: "Localización de hospitales y centros médicos del Municipio de Santa Cruz de la Sierra 2017"
description: "El mapa localiza los hospitales y centros médicos que se encuentra en la ciudad del Municipio de Santa Cruz de la Sierra, información obtenida de la página web del Concejo Municipal de Santa Cruz de la Sierra, actualizados a julio del 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_red_salud_municipal_sc"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_red_salud_municipal_sc)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_salud_municipal_sc/metadata.json"
    title: "Metadatos de geonode:red_salud_municipal_sc en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_salud_municipal_sc/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de hospitales y centros médicos del Municipio de Santa Cruz de la Sierra 2017"
    alt_label:
      - "geonode:red_salud_municipal_sc"
      - "geodatosbolivia_presidencia_geobolivia_geonode_red_salud_municipal_sc"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_red_salud_municipal_sc/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3780
      sha256: "57faff75488bab3337213315d93fe9530fd30ff6f31d091237e79c7633d81c31"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_red_salud_municipal_sc/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5835
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_red_salud_municipal_sc/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18208
      sha256: "547ce541c5ee2cedc1d11e2fc4b387e9fa5cc296cc4850278a921f348564f3fe"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_salud_municipal_sc/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_salud_municipal_sc/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_salud_municipal_sc/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.206985, -17.882153, -62.827474, -17.643879]
---

# Localización de hospitales y centros médicos del Municipio de Santa Cruz de la Sierra 2017

El mapa localiza los hospitales y centros médicos que se encuentra en la ciudad del Municipio de Santa Cruz de la Sierra, información obtenida de la página web del Concejo Municipal de Santa Cruz de la Sierra, actualizados a julio del 2017.

## Ficha técnica

- **Capa original:** `geonode:red_salud_municipal_sc`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_red_salud_municipal_sc`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_red_salud_municipal_sc)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 21
- **Extensión WGS84:** `[-63.206985, -17.882153, -62.827474, -17.643879]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_salud_municipal_sc/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_red_salud_municipal_sc) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_red_salud_municipal_sc`).
[^metadata]: Metadatos de geonode:red_salud_municipal_sc en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_salud_municipal_sc/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_salud_municipal_sc/datapackage.json`).
