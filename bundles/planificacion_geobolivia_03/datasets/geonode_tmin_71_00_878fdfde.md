---
type: "Dataset"
title: "Temperaturas mínimas anuales de Bolivia - SENAMHI (2014)"
description: "Esta información presenta la distribución de temperaturas mínimas medias anuales en grados centígrados, brindando un panorama del comportamiento anual de temperaturas mínimas en nuestro país. Elaborado por el Servicio Nacional de Meteorologia e Hidrología (SENAMHI) con datos actualizados a mayo de…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_tmin_71_00_878fdfde"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_tmin_71_00_878fdfde)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tmin_71_00_878fdfde/metadata.json"
    title: "Metadatos de geonode:tmin_71_00_878fdfde en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tmin_71_00_878fdfde/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Temperaturas mínimas anuales de Bolivia - SENAMHI (2014)"
    alt_label:
      - "geonode:tmin_71_00_878fdfde"
      - "geodatosbolivia_planificacion_geobolivia_geonode_tmin_71_00_878fdfde"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_tmin_71_00_878fdfde/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 877512
      sha256: "e653cd67bfaadb753b73907d16ebb64991ecb674861135eeda9d4673e385e780"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_tmin_71_00_878fdfde/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1902594
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_tmin_71_00_878fdfde/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 166325
      sha256: "e2f4d773d656debf403dd619b6822728daaf6c44412ea8aa49618f3bed17a15b"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tmin_71_00_878fdfde/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tmin_71_00_878fdfde/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tmin_71_00_878fdfde/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.5258, -22.9, -57.5054, -9.713754]
---

# Temperaturas mínimas anuales de Bolivia - SENAMHI (2014)

Esta información presenta la distribución de temperaturas mínimas medias anuales en grados centígrados, brindando un panorama del comportamiento anual de temperaturas mínimas en nuestro país. Elaborado por el Servicio Nacional de Meteorologia e Hidrología (SENAMHI) con datos actualizados a mayo de 2014.

## Ficha técnica

- **Capa original:** `geonode:tmin_71_00_878fdfde`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_tmin_71_00_878fdfde`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_tmin_71_00_878fdfde)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 64
- **Extensión WGS84:** `[-69.5258, -22.9, -57.5054, -9.713754]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tmin_71_00_878fdfde/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_tmin_71_00_878fdfde) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_tmin_71_00_878fdfde`).
[^metadata]: Metadatos de geonode:tmin_71_00_878fdfde en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tmin_71_00_878fdfde/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tmin_71_00_878fdfde/datapackage.json`).
