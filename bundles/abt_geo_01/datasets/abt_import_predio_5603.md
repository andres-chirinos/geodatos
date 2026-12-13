---
type: "Dataset"
title: "import_predio_5603"
description: "Capa vectorial abt:import_predio_5603 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_predio_5603"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_predio_5603)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_predio_5603/metadata.json"
    title: "Metadatos de abt:import_predio_5603 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_predio_5603/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_predio_5603"
    alt_label:
      - "abt:import_predio_5603"
      - "geodatosbolivia_abt_geo_abt_import_predio_5603"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_predio_5603/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16423
      sha256: "a46f19af03006701b9c726cf7fd9a4dc0c0ddc1ac86aab43a6ca5fc72a73001e"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_predio_5603/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19096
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_predio_5603/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_predio_5603/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_predio_5603/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.713051, -17.705485, -65.693936, -17.683655]
---

# import_predio_5603

Capa vectorial abt:import_predio_5603 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_predio_5603`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_predio_5603`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_predio_5603)[^archive]
- **Fecha de archivado:** `2026-11-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.713051, -17.705485, -65.693936, -17.683655]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_predio_5603/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_predio_5603) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_predio_5603`).
[^metadata]: Metadatos de abt:import_predio_5603 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_predio_5603/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_predio_5603/datapackage.json`).
