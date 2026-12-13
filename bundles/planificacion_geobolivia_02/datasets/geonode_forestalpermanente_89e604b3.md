---
type: "Dataset"
title: "Tierras de producción forestal permanente en Bolivia (2001)"
description: "Información geoespacial de las tierras de producción forestal permanente en Bolivia, aquellas que por sus características poseen dicha capacidad actual o potencial de uso mayor, sean fiscales o privadas. Aprobado mediante DS 26075 de febrero del 2001, define 41.235.487 hectáreas como espacios aptos…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_forestalpermanente_89e604b3"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_forestalpermanente_89e604b3)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_forestalpermanente_89e604b3/metadata.json"
    title: "Metadatos de geonode:forestalpermanente_89e604b3 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_forestalpermanente_89e604b3/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tierras de producción forestal permanente en Bolivia (2001)"
    alt_label:
      - "geonode:forestalpermanente_89e604b3"
      - "geodatosbolivia_planificacion_geobolivia_geonode_forestalpermanente_89e604b3"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_forestalpermanente_89e604b3/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1234096
      sha256: "c0d4e30c54e00ac57245da2f07a91047da6b0c375503cb1fff13e513febb5c4e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_forestalpermanente_89e604b3/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2834783
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_forestalpermanente_89e604b3/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 289455
      sha256: "54878c0d6c6c3e9c8885a9d321154f114759b5e9aedcca06569256afdae4d848"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_forestalpermanente_89e604b3/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_forestalpermanente_89e604b3/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_forestalpermanente_89e604b3/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.503261, -22.706731, -57.425812, -9.65079]
---

# Tierras de producción forestal permanente en Bolivia (2001)

Información geoespacial de las tierras de producción forestal permanente en Bolivia, aquellas que por sus características poseen dicha capacidad actual o potencial de uso mayor, sean fiscales o privadas. Aprobado mediante DS 26075 de febrero del 2001, define 41.235.487 hectáreas como espacios aptos para el uso forestal productivo por su capacidad de uso mayor, espacio que representa 48% del total del territorio nacional.

## Ficha técnica

- **Capa original:** `geonode:forestalpermanente_89e604b3`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_forestalpermanente_89e604b3`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_forestalpermanente_89e604b3)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 154
- **Extensión WGS84:** `[-69.503261, -22.706731, -57.425812, -9.65079]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_forestalpermanente_89e604b3/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_forestalpermanente_89e604b3) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_forestalpermanente_89e604b3`).
[^metadata]: Metadatos de geonode:forestalpermanente_89e604b3 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_forestalpermanente_89e604b3/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_forestalpermanente_89e604b3/datapackage.json`).
