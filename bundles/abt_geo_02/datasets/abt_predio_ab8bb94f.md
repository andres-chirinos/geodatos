---
type: "Dataset"
title: "predio_ab8bb94f"
description: "Capa vectorial abt:predio_ab8bb94f de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_ab8bb94f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_ab8bb94f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_ab8bb94f/metadata.json"
    title: "Metadatos de abt:predio_ab8bb94f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_ab8bb94f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_ab8bb94f"
    alt_label:
      - "abt:predio_ab8bb94f"
      - "geodatosbolivia_abt_geo_abt_predio_ab8bb94f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_ab8bb94f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2475
      sha256: "da78f5e85dd6c42b61ddd6cd44cdaf8025711d8374b37ef1e5e1c3e5c68c18dd"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_ab8bb94f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2686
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_ab8bb94f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_ab8bb94f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_ab8bb94f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.373304, -18.945078, -65.37149, -18.94361]
---

# predio_ab8bb94f

Capa vectorial abt:predio_ab8bb94f de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_ab8bb94f`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_ab8bb94f`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_ab8bb94f)[^archive]
- **Fecha de archivado:** `2026-12-08`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-65.373304, -18.945078, -65.37149, -18.94361]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_ab8bb94f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_ab8bb94f) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_ab8bb94f`).
[^metadata]: Metadatos de abt:predio_ab8bb94f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_ab8bb94f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_ab8bb94f/datapackage.json`).
