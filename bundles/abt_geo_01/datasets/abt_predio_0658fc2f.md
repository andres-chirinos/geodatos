---
type: "Dataset"
title: "predio_0658fc2f"
description: "Capa vectorial abt:predio_0658fc2f de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_0658fc2f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_0658fc2f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_0658fc2f/metadata.json"
    title: "Metadatos de abt:predio_0658fc2f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_0658fc2f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-26T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio_0658fc2f"
    alt_label:
      - "abt:predio_0658fc2f"
      - "geodatosbolivia_abt_geo_abt_predio_0658fc2f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_0658fc2f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10614
      sha256: "3b699d5557685b7f757181f15fde7cb2591c467436b94393a28096c42b3842f2"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_predio_0658fc2f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19766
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_0658fc2f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_0658fc2f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_0658fc2f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.080053, -17.766633, -65.073943, -17.760264]
---

# predio_0658fc2f

Capa vectorial abt:predio_0658fc2f de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:predio_0658fc2f`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_predio_0658fc2f`](https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_0658fc2f)[^archive]
- **Fecha de archivado:** `2026-11-26`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.080053, -17.766633, -65.073943, -17.760264]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_0658fc2f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_predio_0658fc2f) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_predio_0658fc2f`).
[^metadata]: Metadatos de abt:predio_0658fc2f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_0658fc2f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_predio_0658fc2f/datapackage.json`).
