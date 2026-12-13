---
type: "Dataset"
title: "Plan Director Cuenca Río Arque y Tapacarí - Municipios, Bolivia"
description: "Información geoespacial de los 12 municipios que conforman la cuenca del río Arque y Tapacarí. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_crioarque_tapacari_municipios_94abd987"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_crioarque_tapacari_municipios_94abd987)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crioarque_tapacari_municipios_94abd987/metadata.json"
    title: "Metadatos de geonode:crioarque_tapacari_municipios_94abd987 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crioarque_tapacari_municipios_94abd987/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Arque y Tapacarí - Municipios, Bolivia"
    alt_label:
      - "geonode:crioarque_tapacari_municipios_94abd987"
      - "geodatosbolivia_planificacion_geobolivia_geonode_crioarque_tapacari_municipios_94abd987"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_crioarque_tapacari_municipios_94abd987/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 142469
      sha256: "68254ebef9d047ee2a5e1befd8b89a763aa7051a51949831354100e8945a9926"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_crioarque_tapacari_municipios_94abd987/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 435332
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_crioarque_tapacari_municipios_94abd987/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 73304
      sha256: "43d605962c15241e6f22d999bb32bb55f911247b4471a04ecbda9ee8d68d8383"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crioarque_tapacari_municipios_94abd987/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crioarque_tapacari_municipios_94abd987/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crioarque_tapacari_municipios_94abd987/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.205576, -18.616232, -65.618746, -16.829722]
---

# Plan Director Cuenca Río Arque y Tapacarí - Municipios, Bolivia

Información geoespacial de los 12 municipios que conforman la cuenca del río Arque y Tapacarí. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020.

## Ficha técnica

- **Capa original:** `geonode:crioarque_tapacari_municipios_94abd987`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_crioarque_tapacari_municipios_94abd987`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_crioarque_tapacari_municipios_94abd987)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12
- **Extensión WGS84:** `[-67.205576, -18.616232, -65.618746, -16.829722]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crioarque_tapacari_municipios_94abd987/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_crioarque_tapacari_municipios_94abd987) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_crioarque_tapacari_municipios_94abd987`).
[^metadata]: Metadatos de geonode:crioarque_tapacari_municipios_94abd987 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crioarque_tapacari_municipios_94abd987/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crioarque_tapacari_municipios_94abd987/datapackage.json`).
