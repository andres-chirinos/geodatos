---
type: "Dataset"
title: "import_rodal2_7789"
description: "Capa vectorial abt:import_rodal2_7789 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodal2_7789"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_rodal2_7789)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal2_7789/metadata.json"
    title: "Metadatos de abt:import_rodal2_7789 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal2_7789/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_rodal2_7789"
    alt_label:
      - "abt:import_rodal2_7789"
      - "geodatosbolivia_abt_geo_abt_import_rodal2_7789"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodal2_7789/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6810
      sha256: "06879c73c99cc37db0d88e9070b1aa885ccacc56549b0e038486f06f6b3587a0"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_rodal2_7789/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2010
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal2_7789/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal2_7789/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal2_7789/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.154957, -17.655, -65.153216, -17.654003]
---

# import_rodal2_7789

Capa vectorial abt:import_rodal2_7789 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_rodal2_7789`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_rodal2_7789`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodal2_7789)[^archive]
- **Fecha de archivado:** `2026-12-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.154957, -17.655, -65.153216, -17.654003]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal2_7789/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_rodal2_7789) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_rodal2_7789`).
[^metadata]: Metadatos de abt:import_rodal2_7789 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal2_7789/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_rodal2_7789/datapackage.json`).
