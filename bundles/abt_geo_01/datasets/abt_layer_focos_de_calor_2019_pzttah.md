---
type: "Dataset"
title: "layer_focos_de_calor_2019_pzttah"
description: "Capa vectorial abt:layer_focos_de_calor_2019_pzttah de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2019_pzttah"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2019_pzttah)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_focos_de_calor_2019_pzttah/metadata.json"
    title: "Metadatos de abt:layer_focos_de_calor_2019_pzttah en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_focos_de_calor_2019_pzttah/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_focos_de_calor_2019_pzttah"
    alt_label:
      - "abt:layer_focos_de_calor_2019_pzttah"
      - "geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2019_pzttah"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2019_pzttah/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 27254348
      sha256: "87ba21c1762bfc5bc00a7958acb23da8ed316ad8104e2bf10e8a7babfdbc0ef8"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2019_pzttah/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 485148099
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2019_pzttah/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 13317810
      sha256: "f6590d5f56fbab398d379517ab32d6e9f372837c9b827aa3ccf81bbfdd6ea0e4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_focos_de_calor_2019_pzttah/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_focos_de_calor_2019_pzttah/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_focos_de_calor_2019_pzttah/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.58823, -22.86365, -57.59075, -9.678]
---

# layer_focos_de_calor_2019_pzttah

Capa vectorial abt:layer_focos_de_calor_2019_pzttah de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:layer_focos_de_calor_2019_pzttah`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2019_pzttah`](https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2019_pzttah)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 838099
- **Extensión WGS84:** `[-69.58823, -22.86365, -57.59075, -9.678]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_focos_de_calor_2019_pzttah/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2019_pzttah) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2019_pzttah`).
[^metadata]: Metadatos de abt:layer_focos_de_calor_2019_pzttah en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_focos_de_calor_2019_pzttah/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_focos_de_calor_2019_pzttah/datapackage.json`).
