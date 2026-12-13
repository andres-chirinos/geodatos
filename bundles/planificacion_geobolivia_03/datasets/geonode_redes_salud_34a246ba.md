---
type: "Dataset"
title: "Redes de Salud en Bolivia (2024)"
description: "Muestra la delimitación de las redes de salud en Bolivia, presentando la estructura del sistema de salud en los distintos niveles a tiempo de responder a las exigencias emergentes de las políticas de salud del país. Elaborado por el Ministerio de Salud con datos actualizados al año 2024."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_redes_salud_34a246ba"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_redes_salud_34a246ba)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redes_salud_34a246ba/metadata.json"
    title: "Metadatos de geonode:redes_salud_34a246ba en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redes_salud_34a246ba/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Redes de Salud en Bolivia (2024)"
    alt_label:
      - "geonode:redes_salud_34a246ba"
      - "geodatosbolivia_planificacion_geobolivia_geonode_redes_salud_34a246ba"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_redes_salud_34a246ba/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4167376
      sha256: "99d4c136499d873e6b93c615feaa1d31b8b9d21e442fb15eb7ac572233b16cc7"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_redes_salud_34a246ba/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13196933
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_redes_salud_34a246ba/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 742878
      sha256: "495d57822a9cdacf4828e83fdbeeef7d1656663ab407cf9a168af0bda8bd99f5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redes_salud_34a246ba/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redes_salud_34a246ba/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redes_salud_34a246ba/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.64573, -22.906852, -57.454855, -9.669758]
---

# Redes de Salud en Bolivia (2024)

Muestra la delimitación de las redes de salud en Bolivia, presentando la estructura del sistema de salud en los distintos niveles a tiempo de responder a las exigencias emergentes de las políticas de salud del país. Elaborado por el Ministerio de Salud con datos actualizados al año 2024.

## Ficha técnica

- **Capa original:** `geonode:redes_salud_34a246ba`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_redes_salud_34a246ba`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_redes_salud_34a246ba)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 106
- **Extensión WGS84:** `[-69.64573, -22.906852, -57.454855, -9.669758]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redes_salud_34a246ba/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_redes_salud_34a246ba) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_redes_salud_34a246ba`).
[^metadata]: Metadatos de geonode:redes_salud_34a246ba en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redes_salud_34a246ba/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redes_salud_34a246ba/datapackage.json`).
