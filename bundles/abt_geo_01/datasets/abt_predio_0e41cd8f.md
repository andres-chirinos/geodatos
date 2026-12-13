---
type: "Dataset"
title: "predio_0e41cd8f"
description: "Capa vectorial abt:predio_0e41cd8f de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_0e41cd8f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_0e41cd8f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_0e41cd8f/metadata.json"
    title: "Metadatos de abt:predio_0e41cd8f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_0e41cd8f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-10T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_0e41cd8f"
    alt_label:
      - "abt:predio_0e41cd8f"
      - "geodatosbolivia_abt_geo_abt_predio_0e41cd8f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_0e41cd8f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6992
      sha256: "a6a303b6498232c8b19fb80e2cd69f06d23fb450e99c8d1c74e7c85dd2da24f1"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_0e41cd8f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1389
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_0e41cd8f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_0e41cd8f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_0e41cd8f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.38077, -17.567702, -65.379853, -17.566185]
---

# predio_0e41cd8f

Capa vectorial abt:predio_0e41cd8f de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_0e41cd8f`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_0e41cd8f`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_0e41cd8f)[^archive]
- **Fecha de archivado:** `2026-12-10`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.38077, -17.567702, -65.379853, -17.566185]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_0e41cd8f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_0e41cd8f) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_0e41cd8f`).
[^metadata]: Metadatos de abt:predio_0e41cd8f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_0e41cd8f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_0e41cd8f/datapackage.json`).
