---
type: "Dataset"
title: "Brecha de género en la conclusión de secundaria por departamento (2012–2022)"
description: "Presenta la brecha de género en la tasa de termino a 6to de secundaria, identifica a nivel departamental el tránsito de alumnos del nivel primario hacia el nivel secundario en función del tipo de género y la posibilidad de conclusión del nivel secundario. Elaborado por el Ministerio de Educación y…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_br_secundaria_off_94b76d68"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_br_secundaria_off_94b76d68)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_br_secundaria_off_94b76d68/metadata.json"
    title: "Metadatos de geonode:br_secundaria_off_94b76d68 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_br_secundaria_off_94b76d68/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Brecha de género en la conclusión de secundaria por departamento (2012–2022)"
    alt_label:
      - "geonode:br_secundaria_off_94b76d68"
      - "geodatosbolivia_planificacion_geobolivia_geonode_br_secundaria_off_94b76d68"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_br_secundaria_off_94b76d68/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1730429
      sha256: "2a43662f6807e1490ae50c3a6812ddea9c4bf968533b740a200f2295722d5b1b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_br_secundaria_off_94b76d68/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5069457
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_br_secundaria_off_94b76d68/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 217112
      sha256: "65c2667e4941a35fbd96202f532c618cd84ab19253ceff419b1668e7a645653f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_br_secundaria_off_94b76d68/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_br_secundaria_off_94b76d68/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_br_secundaria_off_94b76d68/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644825, -22.906568, -57.454433, -9.669631]
---

# Brecha de género en la conclusión de secundaria por departamento (2012–2022)

Presenta la brecha de género en la tasa de termino a 6to de secundaria, identifica a nivel departamental el tránsito de alumnos del nivel primario hacia el nivel secundario en función del tipo de género y la posibilidad de conclusión del nivel secundario. Elaborado por el Ministerio de Educación y Culturas) y proyecciones (Instituto Nacional de Estadística).

## Ficha técnica

- **Capa original:** `geonode:br_secundaria_off_94b76d68`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_br_secundaria_off_94b76d68`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_br_secundaria_off_94b76d68)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.644825, -22.906568, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_br_secundaria_off_94b76d68/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_br_secundaria_off_94b76d68) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_br_secundaria_off_94b76d68`).
[^metadata]: Metadatos de geonode:br_secundaria_off_94b76d68 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_br_secundaria_off_94b76d68/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_br_secundaria_off_94b76d68/datapackage.json`).
