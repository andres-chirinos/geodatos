---
type: "Dataset"
title: "predio_4688816c"
description: "Capa vectorial abt:predio_4688816c de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_4688816c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_4688816c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_4688816c/metadata.json"
    title: "Metadatos de abt:predio_4688816c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_4688816c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_4688816c"
    alt_label:
      - "abt:predio_4688816c"
      - "geodatosbolivia_abt_geo_abt_predio_4688816c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_4688816c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4148
      sha256: "5000c38fd5b3616506ac17453172710fb79c08f098d5b579d138548f4419cb1b"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_4688816c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1527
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_4688816c/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_4688816c/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_4688816c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.447145, -17.131135, -64.416424, -17.099999]
---

# predio_4688816c

Capa vectorial abt:predio_4688816c de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_4688816c`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_4688816c`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_4688816c)[^archive]
- **Fecha de archivado:** `2026-11-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-64.447145, -17.131135, -64.416424, -17.099999]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_4688816c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_4688816c) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_4688816c`).
[^metadata]: Metadatos de abt:predio_4688816c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_4688816c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_4688816c/datapackage.json`).
