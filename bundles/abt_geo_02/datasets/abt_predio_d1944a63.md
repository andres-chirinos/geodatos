---
type: "Dataset"
title: "predio_d1944a63"
description: "Capa vectorial abt:predio_d1944a63 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_d1944a63"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_d1944a63)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_d1944a63/metadata.json"
    title: "Metadatos de abt:predio_d1944a63 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_d1944a63/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_d1944a63"
    alt_label:
      - "abt:predio_d1944a63"
      - "geodatosbolivia_abt_geo_abt_predio_d1944a63"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_d1944a63/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3918
      sha256: "0ec164b3084fd60605cdf9fb4406a1b3d41dfebf123c1b34a18df97de70e52dc"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_d1944a63/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 870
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_d1944a63/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_d1944a63/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_d1944a63/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.584123, -17.663894, -63.569542, -17.637338]
---

# predio_d1944a63

Capa vectorial abt:predio_d1944a63 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_d1944a63`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_d1944a63`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_d1944a63)[^archive]
- **Fecha de archivado:** `2026-12-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-63.584123, -17.663894, -63.569542, -17.637338]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_d1944a63/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_d1944a63) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_d1944a63`).
[^metadata]: Metadatos de abt:predio_d1944a63 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_d1944a63/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_d1944a63/datapackage.json`).
