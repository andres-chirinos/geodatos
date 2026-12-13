---
type: "Dataset"
title: "sorgo_chiqu"
description: "Capa vectorial iniaf:sorgo_chiqu de GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_sorgo_chiqu"
    title: "Ítem archivado en Archive.org (geodatosbolivia_iniaf_geo_iniaf_sorgo_chiqu)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_sorgo_chiqu/metadata.json"
    title: "Metadatos de iniaf:sorgo_chiqu en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_sorgo_chiqu/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "sorgo_chiqu"
    alt_label:
      - "iniaf:sorgo_chiqu"
      - "geodatosbolivia_iniaf_geo_iniaf_sorgo_chiqu"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_sorgo_chiqu/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 23856401
      sha256: "c5ff490783636790deab40541e88c2a3c4817c36b6a773c8f518ebaac2e82462"
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_sorgo_chiqu/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 64995974
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_sorgo_chiqu/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 4170578
      sha256: "822e22a76571ead4fade52289c73b9338ca5c85d38835502e0231f300fd48dd5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_sorgo_chiqu/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_sorgo_chiqu/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_sorgo_chiqu/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.165986, -17.525375, -59.495711, -13.811283]
---

# sorgo_chiqu

Capa vectorial iniaf:sorgo_chiqu de GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal archivada en Archive.org.

## Ficha técnica

- **Capa original:** `iniaf:sorgo_chiqu`[^metadata]
- **Fuente:** [GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal](../services/iniaf_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_iniaf_geo_iniaf_sorgo_chiqu`](https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_sorgo_chiqu)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4507
- **Extensión WGS84:** `[-65.165986, -17.525375, -59.495711, -13.811283]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_sorgo_chiqu/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_iniaf_geo_iniaf_sorgo_chiqu) (`https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_sorgo_chiqu`).
[^metadata]: Metadatos de iniaf:sorgo_chiqu en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_sorgo_chiqu/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_sorgo_chiqu/datapackage.json`).
