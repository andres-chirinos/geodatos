---
type: "Dataset"
title: "import_prueba_limite_7374"
description: "Capa vectorial abt:import_prueba_limite_7374 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "abt_geo"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_abt_geo_abt_import_prueba_limite_7374"
    title: "Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_prueba_limite_7374)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_prueba_limite_7374/metadata.json"
    title: "Metadatos de abt:import_prueba_limite_7374 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_prueba_limite_7374/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-03T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "import_prueba_limite_7374"
    alt_label:
      - "abt:import_prueba_limite_7374"
      - "geodatosbolivia_abt_geo_abt_import_prueba_limite_7374"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_prueba_limite_7374/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4240
      sha256: "e216c278cde851408e61deab684932a0dae64b18ac8f18fce178874cb4fa955c"
    - ref: "https://archive.org/download/geodatosbolivia_abt_geo_abt_import_prueba_limite_7374/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 985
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_prueba_limite_7374/collection.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_prueba_limite_7374/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_prueba_limite_7374/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.70302, -14.622052, -69.690487, -14.612841]
---

# import_prueba_limite_7374

Capa vectorial abt:import_prueba_limite_7374 de GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra archivada en Archive.org.

## Ficha técnica

- **Capa original:** `abt:import_prueba_limite_7374`[^metadata]
- **Fuente:** [GeoServer de la Autoridad de Fiscalización y Control Social de Bosques y Tierra](../services/abt_geo.md)
- **Ítem Archive.org:** [`geodatosbolivia_abt_geo_abt_import_prueba_limite_7374`](https://archive.org/details/geodatosbolivia_abt_geo_abt_import_prueba_limite_7374)[^archive]
- **Fecha de archivado:** `2026-12-03`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-69.70302, -14.622052, -69.690487, -14.612841]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_prueba_limite_7374/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_abt_geo_abt_import_prueba_limite_7374) (`https://archive.org/details/geodatosbolivia_abt_geo_abt_import_prueba_limite_7374`).
[^metadata]: Metadatos de abt:import_prueba_limite_7374 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_prueba_limite_7374/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/abt_geo/abt_import_prueba_limite_7374/datapackage.json`).
