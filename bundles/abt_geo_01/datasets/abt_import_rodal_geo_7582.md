---
type: "Dataset"
title: "import_rodal_geo_7582"
description: "Capa vectorial abt:import_rodal_geo_7582 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodal_geo_7582"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_rodal_geo_7582)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal_geo_7582/metadata.json"
    title: "Metadatos de abt:import_rodal_geo_7582 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal_geo_7582/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_rodal_geo_7582"
    alt_label:
      - "abt:import_rodal_geo_7582"
      - "geodatosbolivia_abt_geo_abt_import_rodal_geo_7582"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodal_geo_7582/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10569
      sha256: "e9255fbbdd66ea64f61fe73e67fa9601c965f999aca510e069f4bcc113e14415"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodal_geo_7582/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12008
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal_geo_7582/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal_geo_7582/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal_geo_7582/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.421471, -18.923391, -65.418729, -18.917133]
---

# import_rodal_geo_7582

Capa vectorial abt:import_rodal_geo_7582 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_rodal_geo_7582`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_rodal_geo_7582`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodal_geo_7582)[^archive]
- **Fecha de archivado:** `2026-12-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.421471, -18.923391, -65.418729, -18.917133]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal_geo_7582/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_rodal_geo_7582) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodal_geo_7582`).
[^metadata]: Metadatos de abt:import_rodal_geo_7582 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal_geo_7582/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal_geo_7582/datapackage.json`).
