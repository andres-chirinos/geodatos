---
type: "Dataset"
title: "Localización de Recintos Electorales - Elecciones Generales 2020_ Bolivia"
description: "El mapa muestra las localizaciones de los recintos electorales para las elecciones generales 2020 que se desarrollaran este domingo 18 de octubre del presente año en todo el territorio nacional, son un total de 5.368 recintos. Un recinto electoral es la infraestructura o ambiente ubicado en un asie…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_recintos_06_10_2020"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_recintos_06_10_2020)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_recintos_06_10_2020/metadata.json"
    title: "Metadatos de geonode:recintos_06_10_2020 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_recintos_06_10_2020/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Recintos Electorales - Elecciones Generales 2020_ Bolivia"
    alt_label:
      - "geonode:recintos_06_10_2020"
      - "geodatosbolivia_presidencia_geobolivia_geonode_recintos_06_10_2020"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_recintos_06_10_2020/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 439395
      sha256: "a582063e3442780456e3daf3199f5d5d502ae32a68d42f77da5493296cc73b00"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_recintos_06_10_2020/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2296083
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_recintos_06_10_2020/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 118499
      sha256: "6319c539b568297a64460fe394273b96268515434d1456f6264a223e58da5736"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_recintos_06_10_2020/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_recintos_06_10_2020/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_recintos_06_10_2020/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.56477, -22.8059, -57.70963, -10.057803]
---

# Localización de Recintos Electorales - Elecciones Generales 2020_ Bolivia

El mapa muestra las localizaciones de los recintos electorales para las elecciones generales 2020 que se desarrollaran este domingo 18 de octubre del presente año en todo el territorio nacional, son un total de 5.368 recintos. Un recinto electoral es la infraestructura o ambiente ubicado en un asiento electoral, donde se instalan una o varias mesas de sufragio para que la ciudadanía habilitada concurra a emitir su voto en el proceso electoral. Información proporcionada por la Unidad de Geografía y Logística Electoral del Tribunal Supremo Electoral que es parte del Órgano Electoral Plurinacional de Bolivia en fecha 13 de octubre del 2020.

## Ficha técnica

- **Capa original:** `geonode:recintos_06_10_2020`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_recintos_06_10_2020`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_recintos_06_10_2020)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5368
- **Extensión WGS84:** `[-69.56477, -22.8059, -57.70963, -10.057803]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_recintos_06_10_2020/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_recintos_06_10_2020) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_recintos_06_10_2020`).
[^metadata]: Metadatos de geonode:recintos_06_10_2020 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_recintos_06_10_2020/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_recintos_06_10_2020/datapackage.json`).
