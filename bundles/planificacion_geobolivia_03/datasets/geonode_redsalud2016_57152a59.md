---
type: "Dataset"
title: "Redes de Salud en Bolivia (2016)"
description: "Delimitación de las redes de salud en Bolivia, presentando la estructura del sistema de salud en los distintos niveles a tiempo de responder a las exigencias emergentes de las políticas de salud del país. Elaborado por el Ministerio de Salud con datos actualizados al año 2016."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_redsalud2016_57152a59"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_redsalud2016_57152a59)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redsalud2016_57152a59/metadata.json"
    title: "Metadatos de geonode:redsalud2016_57152a59 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redsalud2016_57152a59/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Redes de Salud en Bolivia (2016)"
    alt_label:
      - "geonode:redsalud2016_57152a59"
      - "geodatosbolivia_planificacion_geobolivia_geonode_redsalud2016_57152a59"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_redsalud2016_57152a59/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4292052
      sha256: "5996d0b576f1215bb8e9ade0d799caf439c7cc5d1feb75d63adab5610bbcdbb7"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_redsalud2016_57152a59/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13628017
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_redsalud2016_57152a59/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 760485
      sha256: "d80a801a51d8df8278876a3768dfad65ce202618f56c447e96e3ae1a3e463722"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redsalud2016_57152a59/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redsalud2016_57152a59/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redsalud2016_57152a59/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.64573, -22.906852, -57.454855, -9.669758]
---

# Redes de Salud en Bolivia (2016)

Delimitación de las redes de salud en Bolivia, presentando la estructura del sistema de salud en los distintos niveles a tiempo de responder a las exigencias emergentes de las políticas de salud del país. Elaborado por el Ministerio de Salud con datos actualizados al año 2016.

## Ficha técnica

- **Capa original:** `geonode:redsalud2016_57152a59`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_redsalud2016_57152a59`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_redsalud2016_57152a59)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 105
- **Extensión WGS84:** `[-69.64573, -22.906852, -57.454855, -9.669758]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redsalud2016_57152a59/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_redsalud2016_57152a59) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_redsalud2016_57152a59`).
[^metadata]: Metadatos de geonode:redsalud2016_57152a59 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redsalud2016_57152a59/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redsalud2016_57152a59/datapackage.json`).
