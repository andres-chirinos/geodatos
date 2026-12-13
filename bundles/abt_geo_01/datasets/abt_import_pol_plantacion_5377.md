---
type: "Dataset"
title: "import_pol_plantacion_5377"
description: "Capa vectorial abt:import_pol_plantacion_5377 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_pol_plantacion_5377"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_pol_plantacion_5377)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pol_plantacion_5377/metadata.json"
    title: "Metadatos de abt:import_pol_plantacion_5377 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pol_plantacion_5377/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-10T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_pol_plantacion_5377"
    alt_label:
      - "abt:import_pol_plantacion_5377"
      - "geodatosbolivia_abt_geo_abt_import_pol_plantacion_5377"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_pol_plantacion_5377/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6494
      sha256: "a01cb9970a156e88ce0ab44c34f3ce5005975e1b629059de5e0930508dd98019"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_pol_plantacion_5377/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1391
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pol_plantacion_5377/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pol_plantacion_5377/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pol_plantacion_5377/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.677297, -17.533121, -65.675739, -17.531274]
---

# import_pol_plantacion_5377

Capa vectorial abt:import_pol_plantacion_5377 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_pol_plantacion_5377`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_pol_plantacion_5377`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_pol_plantacion_5377)[^archive]
- **Fecha de archivado:** `2026-11-10`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.677297, -17.533121, -65.675739, -17.531274]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pol_plantacion_5377/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_pol_plantacion_5377) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_pol_plantacion_5377`).
[^metadata]: Metadatos de abt:import_pol_plantacion_5377 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pol_plantacion_5377/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_pol_plantacion_5377/datapackage.json`).
