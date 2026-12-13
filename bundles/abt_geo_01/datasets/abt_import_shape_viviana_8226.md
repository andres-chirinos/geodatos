---
type: "Dataset"
title: "import_shape_viviana_8226"
description: "Capa vectorial abt:import_shape_viviana_8226 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_shape_viviana_8226"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_shape_viviana_8226)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shape_viviana_8226/metadata.json"
    title: "Metadatos de abt:import_shape_viviana_8226 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shape_viviana_8226/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-10T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_shape_viviana_8226"
    alt_label:
      - "abt:import_shape_viviana_8226"
      - "geodatosbolivia_abt_geo_abt_import_shape_viviana_8226"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_shape_viviana_8226/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6259
      sha256: "5e2c64f5488cccff8f770041cc3437f9b8e476d3bc263fb17abbc62bd2ae955e"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_shape_viviana_8226/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2026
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shape_viviana_8226/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shape_viviana_8226/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shape_viviana_8226/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.37324, -18.947108, -65.369283, -18.944003]
---

# import_shape_viviana_8226

Capa vectorial abt:import_shape_viviana_8226 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_shape_viviana_8226`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_shape_viviana_8226`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_shape_viviana_8226)[^archive]
- **Fecha de archivado:** `2026-12-10`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.37324, -18.947108, -65.369283, -18.944003]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shape_viviana_8226/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_shape_viviana_8226) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_shape_viviana_8226`).
[^metadata]: Metadatos de abt:import_shape_viviana_8226 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shape_viviana_8226/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_shape_viviana_8226/datapackage.json`).
