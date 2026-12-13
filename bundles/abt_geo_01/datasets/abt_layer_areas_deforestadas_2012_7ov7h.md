---
type: "Dataset"
title: "layer_areas_deforestadas_2012_7ov7h"
description: "Capa vectorial abt:layer_areas_deforestadas_2012_7ov7h de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_2012_7ov7h"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_2012_7ov7h)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_deforestadas_2012_7ov7h/metadata.json"
    title: "Metadatos de abt:layer_areas_deforestadas_2012_7ov7h en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_deforestadas_2012_7ov7h/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_areas_deforestadas_2012_7ov7h"
    alt_label:
      - "abt:layer_areas_deforestadas_2012_7ov7h"
      - "geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_2012_7ov7h"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_2012_7ov7h/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3068929
      sha256: "03b2a9a64991ed3ffed4f98a9182db0adc606fe38fd4fae466f4c5b703056835"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_2012_7ov7h/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7257141
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_2012_7ov7h/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 591422
      sha256: "9767eee702c3b903889cd64ba9c2505771112c94b70b73b83f6a5b7d98fea22b"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/abt_geo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_deforestadas_2012_7ov7h/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_deforestadas_2012_7ov7h/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_deforestadas_2012_7ov7h/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.551503, -22.662735, -57.783203, -9.743396]
---

# layer_areas_deforestadas_2012_7ov7h

Capa vectorial abt:layer_areas_deforestadas_2012_7ov7h de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:layer_areas_deforestadas_2012_7ov7h`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_2012_7ov7h`](https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_2012_7ov7h)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 376
- **Extensión WGS84:** `[-69.551503, -22.662735, -57.783203, -9.743396]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_deforestadas_2012_7ov7h/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_2012_7ov7h) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_areas_deforestadas_2012_7ov7h`).
[^metadata]: Metadatos de abt:layer_areas_deforestadas_2012_7ov7h en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_deforestadas_2012_7ov7h/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_areas_deforestadas_2012_7ov7h/datapackage.json`).
