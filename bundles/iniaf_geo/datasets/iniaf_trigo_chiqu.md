---
type: "Dataset"
title: "trigo_chiqu"
description: "Capa vectorial iniaf:trigo_chiqu de GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "iniaf_geo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_trigo_chiqu"
    title: "Ítem archivado en Archive.org (geodatosbolivia_iniaf_geo_iniaf_trigo_chiqu)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_trigo_chiqu/metadata.json"
    title: "Metadatos de iniaf:trigo_chiqu en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_trigo_chiqu/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "trigo_chiqu"
    alt_label:
      - "iniaf:trigo_chiqu"
      - "geodatosbolivia_iniaf_geo_iniaf_trigo_chiqu"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_trigo_chiqu/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 22012671
      sha256: "dd3f5fba93849cb2bdfbee46475951350c215c3cc4a6d7e8a33cc9d3bfe8bfd7"
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_trigo_chiqu/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 59240666
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_trigo_chiqu/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3613550
      sha256: "e710449474fc481443fe1941e6c252ec8dc1939a8c85849b46f4d147a7f543bb"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/iniaf_geo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_trigo_chiqu/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_trigo_chiqu/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_trigo_chiqu/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.165986, -17.525375, -59.495711, -13.811283]
---

# trigo_chiqu

Capa vectorial iniaf:trigo_chiqu de GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal archivada en Archive.org.

## Ficha técnica

- **Capa original:** `iniaf:trigo_chiqu`[^metadata]
- **Fuente:** [GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal](../services/iniaf_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_iniaf_geo_iniaf_trigo_chiqu`](https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_trigo_chiqu)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2423
- **Extensión WGS84:** `[-65.165986, -17.525375, -59.495711, -13.811283]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_trigo_chiqu/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_iniaf_geo_iniaf_trigo_chiqu) (`https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_trigo_chiqu`).
[^metadata]: Metadatos de iniaf:trigo_chiqu en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_trigo_chiqu/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_trigo_chiqu/datapackage.json`).
