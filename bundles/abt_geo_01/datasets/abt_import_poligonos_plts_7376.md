---
type: "Dataset"
title: "import_poligonos_plts_7376"
description: "Capa vectorial abt:import_poligonos_plts_7376 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_poligonos_plts_7376"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_poligonos_plts_7376)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_poligonos_plts_7376/metadata.json"
    title: "Metadatos de abt:import_poligonos_plts_7376 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_poligonos_plts_7376/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-03T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_poligonos_plts_7376"
    alt_label:
      - "abt:import_poligonos_plts_7376"
      - "geodatosbolivia_abt_geo_abt_import_poligonos_plts_7376"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_poligonos_plts_7376/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7046
      sha256: "d11f7595d94c98e125a967f713f086fda4d6400682c91525c21ce7e6584502ad"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_poligonos_plts_7376/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4231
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_poligonos_plts_7376/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_poligonos_plts_7376/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_poligonos_plts_7376/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.74314, -17.445317, -66.733786, -17.419983]
---

# import_poligonos_plts_7376

Capa vectorial abt:import_poligonos_plts_7376 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_poligonos_plts_7376`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_poligonos_plts_7376`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_poligonos_plts_7376)[^archive]
- **Fecha de archivado:** `2026-12-03`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-66.74314, -17.445317, -66.733786, -17.419983]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_poligonos_plts_7376/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_poligonos_plts_7376) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_poligonos_plts_7376`).
[^metadata]: Metadatos de abt:import_poligonos_plts_7376 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_poligonos_plts_7376/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_poligonos_plts_7376/datapackage.json`).
