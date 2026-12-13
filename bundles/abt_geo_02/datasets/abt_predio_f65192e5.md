---
type: "Dataset"
title: "predio_f65192e5"
description: "Capa vectorial abt:predio_f65192e5 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_f65192e5"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_f65192e5)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f65192e5/metadata.json"
    title: "Metadatos de abt:predio_f65192e5 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f65192e5/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-11T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_f65192e5"
    alt_label:
      - "abt:predio_f65192e5"
      - "geodatosbolivia_abt_geo_abt_predio_f65192e5"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_f65192e5/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4875
      sha256: "e883f78481d341782bb1da8e6d6cd95abd865710b7fcf8b94e2b8a3ded662091"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_f65192e5/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1694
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f65192e5/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f65192e5/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f65192e5/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.641025, -17.85635, -65.637764, -17.850121]
---

# predio_f65192e5

Capa vectorial abt:predio_f65192e5 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_f65192e5`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_f65192e5`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_f65192e5)[^archive]
- **Fecha de archivado:** `2026-11-11`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.641025, -17.85635, -65.637764, -17.850121]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f65192e5/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_f65192e5) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_f65192e5`).
[^metadata]: Metadatos de abt:predio_f65192e5 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f65192e5/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_f65192e5/datapackage.json`).
