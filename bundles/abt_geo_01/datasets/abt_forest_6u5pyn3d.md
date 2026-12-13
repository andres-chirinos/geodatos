---
type: "Dataset"
title: "forest_6u5pyn3d"
description: "Capa vectorial abt:forest_6u5pyn3d de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_forest_6u5pyn3d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_forest_6u5pyn3d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_forest_6u5pyn3d/metadata.json"
    title: "Metadatos de abt:forest_6u5pyn3d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_forest_6u5pyn3d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "forest_6u5pyn3d"
    alt_label:
      - "abt:forest_6u5pyn3d"
      - "geodatosbolivia_abt_geo_abt_forest_6u5pyn3d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_forest_6u5pyn3d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4097
      sha256: "018ebab5e6c9c90be16ebbc66a65f0e583ab613a00c679224efd960a988bd34c"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_forest_6u5pyn3d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5419
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_forest_6u5pyn3d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20925
      sha256: "987ac118ce40c350620564fa2cc60cbca079eda6e54015b8f4f4b3969976560c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_forest_6u5pyn3d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_forest_6u5pyn3d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_forest_6u5pyn3d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-60.034161, -18.281549, -59.997118, -18.236496]
---

# forest_6u5pyn3d

Capa vectorial abt:forest_6u5pyn3d de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:forest_6u5pyn3d`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_forest_6u5pyn3d`](https://archive.org/details/geodatosbolivia_abt_geo_abt_forest_6u5pyn3d)[^archive]
- **Fecha de archivado:** `2026-08-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-60.034161, -18.281549, -59.997118, -18.236496]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_forest_6u5pyn3d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_forest_6u5pyn3d) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_forest_6u5pyn3d`).
[^metadata]: Metadatos de abt:forest_6u5pyn3d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_forest_6u5pyn3d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_forest_6u5pyn3d/datapackage.json`).
