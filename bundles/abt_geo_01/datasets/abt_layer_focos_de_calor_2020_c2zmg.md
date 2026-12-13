---
type: "Dataset"
title: "layer_focos_de_calor_2020_c2zmg"
description: "Capa vectorial abt:layer_focos_de_calor_2020_c2zmg de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2020_c2zmg"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2020_c2zmg)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_focos_de_calor_2020_c2zmg/metadata.json"
    title: "Metadatos de abt:layer_focos_de_calor_2020_c2zmg en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_focos_de_calor_2020_c2zmg/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_focos_de_calor_2020_c2zmg"
    alt_label:
      - "abt:layer_focos_de_calor_2020_c2zmg"
      - "geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2020_c2zmg"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2020_c2zmg/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 29173935
      sha256: "f338950ad74fa3b314f7b8e8d02883e50e5b8ecd6f9d191e1173e5377bea0edb"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2020_c2zmg/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 571834411
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2020_c2zmg/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 14131376
      sha256: "f03f022f1b4f7c908b09aeaf076c07562f497dd606e468daf716780eb9c5ec9b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_focos_de_calor_2020_c2zmg/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_focos_de_calor_2020_c2zmg/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_focos_de_calor_2020_c2zmg/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.63103, -22.86446, -57.45692, -9.683564]
---

# layer_focos_de_calor_2020_c2zmg

Capa vectorial abt:layer_focos_de_calor_2020_c2zmg de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:layer_focos_de_calor_2020_c2zmg`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2020_c2zmg`](https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2020_c2zmg)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1000000
- **Extensión WGS84:** `[-69.63103, -22.86446, -57.45692, -9.683564]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_focos_de_calor_2020_c2zmg/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2020_c2zmg) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_layer_focos_de_calor_2020_c2zmg`).
[^metadata]: Metadatos de abt:layer_focos_de_calor_2020_c2zmg en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_focos_de_calor_2020_c2zmg/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_layer_focos_de_calor_2020_c2zmg/datapackage.json`).
