---
type: "Dataset"
title: "predio_680398eb"
description: "Capa vectorial abt:predio_680398eb de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_680398eb"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_680398eb)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_680398eb/metadata.json"
    title: "Metadatos de abt:predio_680398eb en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_680398eb/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-11T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_680398eb"
    alt_label:
      - "abt:predio_680398eb"
      - "geodatosbolivia_abt_geo_abt_predio_680398eb"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_680398eb/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5943
      sha256: "a971aafcd0f8d70ae600fb21cedc0e20cf7e18e9b44e5d1b3d530b8fa6ada7bc"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_680398eb/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2600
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_680398eb/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_680398eb/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_680398eb/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.40978, -16.879789, -65.394882, -16.877432]
---

# predio_680398eb

Capa vectorial abt:predio_680398eb de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_680398eb`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_680398eb`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_680398eb)[^archive]
- **Fecha de archivado:** `2026-11-11`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-65.40978, -16.879789, -65.394882, -16.877432]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_680398eb/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_680398eb) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_680398eb`).
[^metadata]: Metadatos de abt:predio_680398eb en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_680398eb/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_680398eb/datapackage.json`).
