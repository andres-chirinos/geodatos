---
type: "Dataset"
title: "layer_areas_protegidas_nacionales_8x2yd"
description: "Capa vectorial iniaf:layer_areas_protegidas_nacionales_8x2yd de GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_layer_areas_protegidas_nacionales_8x2yd"
    title: "Ítem archivado en Archive.org (geodatosbolivia_iniaf_geo_iniaf_layer_areas_protegidas_nacionales_8x2yd)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_layer_areas_protegidas_nacionales_8x2yd/metadata.json"
    title: "Metadatos de iniaf:layer_areas_protegidas_nacionales_8x2yd en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_layer_areas_protegidas_nacionales_8x2yd/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_areas_protegidas_nacionales_8x2yd"
    alt_label:
      - "iniaf:layer_areas_protegidas_nacionales_8x2yd"
      - "geodatosbolivia_iniaf_geo_iniaf_layer_areas_protegidas_nacionales_8x2yd"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_layer_areas_protegidas_nacionales_8x2yd/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1581169
      sha256: "af6715e1a80bb7366567dab644959d117b94f274079f120758aeab4449787923"
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_layer_areas_protegidas_nacionales_8x2yd/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4104320
    - ref: "https://archive.org/download/geodatosbolivia_iniaf_geo_iniaf_layer_areas_protegidas_nacionales_8x2yd/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 124312
      sha256: "34f33c1fed902bcec9c7585e33a0a4453162bd330a71f1877e1c66eb58ee97e5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_layer_areas_protegidas_nacionales_8x2yd/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_layer_areas_protegidas_nacionales_8x2yd/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_layer_areas_protegidas_nacionales_8x2yd/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.361466, -22.904341, -57.454202, -11.278329]
---

# layer_areas_protegidas_nacionales_8x2yd

Capa vectorial iniaf:layer_areas_protegidas_nacionales_8x2yd de GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal archivada en Archive.org.

## Ficha técnica

- **Capa original:** `iniaf:layer_areas_protegidas_nacionales_8x2yd`[^metadata]
- **Fuente:** [GeoServer del Instituto Nacional de Innovación Agropecuaria y Forestal](../services/iniaf_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_iniaf_geo_iniaf_layer_areas_protegidas_nacionales_8x2yd`](https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_layer_areas_protegidas_nacionales_8x2yd)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 30
- **Extensión WGS84:** `[-69.361466, -22.904341, -57.454202, -11.278329]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_layer_areas_protegidas_nacionales_8x2yd/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_iniaf_geo_iniaf_layer_areas_protegidas_nacionales_8x2yd) (`https://archive.org/details/geodatosbolivia_iniaf_geo_iniaf_layer_areas_protegidas_nacionales_8x2yd`).
[^metadata]: Metadatos de iniaf:layer_areas_protegidas_nacionales_8x2yd en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_layer_areas_protegidas_nacionales_8x2yd/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/iniaf_geo/iniaf_layer_areas_protegidas_nacionales_8x2yd/datapackage.json`).
