---
type: "Dataset"
title: "layer_rios_principales_370ebg"
description: "Capa vectorial iniaf:layer_rios_principales_370ebg de GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_layer_rios_principales_370ebg"
    title: "Ítem archivado en Archive.org (geodatosbolivia_iniaf_geo_iniaf_layer_rios_principales_370ebg)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_layer_rios_principales_370ebg/metadata.json"
    title: "Metadatos de iniaf:layer_rios_principales_370ebg en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_layer_rios_principales_370ebg/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_rios_principales_370ebg"
    alt_label:
      - "iniaf:layer_rios_principales_370ebg"
      - "geodatosbolivia_iniaf_geo_iniaf_layer_rios_principales_370ebg"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_layer_rios_principales_370ebg/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1195281
      sha256: "dd3af9f1990d80a414ef7ba0f392155152f97813d627702e259d7fc9719f38cd"
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_layer_rios_principales_370ebg/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2677558
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_layer_rios_principales_370ebg/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 213577
      sha256: "26d51cd550d2ea615787bc14592304eb094e9e5670766c76cb1629ec9bc28ed9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_layer_rios_principales_370ebg/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_layer_rios_principales_370ebg/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_layer_rios_principales_370ebg/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.540766, -22.868909, -57.719822, -9.677112]
---

# layer_rios_principales_370ebg

Capa vectorial iniaf:layer_rios_principales_370ebg de GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal archivada en Archive.org.

## Ficha técnica

- **Capa original:** `iniaf:layer_rios_principales_370ebg`[^metadata]
- **Fuente:** [GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal](../services/iniaf_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_iniaf_geo_iniaf_layer_rios_principales_370ebg`](https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_layer_rios_principales_370ebg)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 190
- **Extensión WGS84:** `[-69.540766, -22.868909, -57.719822, -9.677112]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_layer_rios_principales_370ebg/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_iniaf_geo_iniaf_layer_rios_principales_370ebg) (`https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_layer_rios_principales_370ebg`).
[^metadata]: Metadatos de iniaf:layer_rios_principales_370ebg en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_layer_rios_principales_370ebg/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_layer_rios_principales_370ebg/datapackage.json`).
