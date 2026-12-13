---
type: "Dataset"
title: "Rutas de recolección de residuos solidos de las ciudades de La Paz y El Alto (2011)"
description: "Información geoespacial de la ubicación e información sobre las rutas de recolección de residuos sólidos en las ciudades de La Paz y El Alto. Elaborado por el Programa Andino de formación y de Investigación sobre la Vulnerabilidad y los Riesgos urbanos - Bolivia, Ecuador, Perú - PACIVUR en el año 2…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_rutas_recoleccion_lpea_7ee3413b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_rutas_recoleccion_lpea_7ee3413b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rutas_recoleccion_lpea_7ee3413b/metadata.json"
    title: "Metadatos de geonode:rutas_recoleccion_lpea_7ee3413b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rutas_recoleccion_lpea_7ee3413b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Rutas de recolección de residuos solidos de las ciudades de La Paz y El Alto (2011)"
    alt_label:
      - "geonode:rutas_recoleccion_lpea_7ee3413b"
      - "geodatosbolivia_planificacion_geobolivia_geonode_rutas_recoleccion_lpea_7ee3413b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_rutas_recoleccion_lpea_7ee3413b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 350023
      sha256: "3250b63ffeb9f8acd16a33e0639fbfaa72516ad2a11b860597b7a0a3f9aca7b8"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_rutas_recoleccion_lpea_7ee3413b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 753598
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_rutas_recoleccion_lpea_7ee3413b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 249411
      sha256: "a0db55b97d8889930c81784d3c99ba846c3d082e8f4077f7616fbddc30a9ec65"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rutas_recoleccion_lpea_7ee3413b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rutas_recoleccion_lpea_7ee3413b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rutas_recoleccion_lpea_7ee3413b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.259064, -16.625042, -68.029082, -16.43798]
---

# Rutas de recolección de residuos solidos de las ciudades de La Paz y El Alto (2011)

Información geoespacial de la ubicación e información sobre las rutas de recolección de residuos sólidos en las ciudades de La Paz y El Alto. Elaborado por el Programa Andino de formación y de Investigación sobre la Vulnerabilidad y los Riesgos urbanos - Bolivia, Ecuador, Perú - PACIVUR en el año 2011.

## Ficha técnica

- **Capa original:** `geonode:rutas_recoleccion_lpea_7ee3413b`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_rutas_recoleccion_lpea_7ee3413b`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_rutas_recoleccion_lpea_7ee3413b)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 155
- **Extensión WGS84:** `[-68.259064, -16.625042, -68.029082, -16.43798]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rutas_recoleccion_lpea_7ee3413b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_rutas_recoleccion_lpea_7ee3413b) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_rutas_recoleccion_lpea_7ee3413b`).
[^metadata]: Metadatos de geonode:rutas_recoleccion_lpea_7ee3413b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rutas_recoleccion_lpea_7ee3413b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rutas_recoleccion_lpea_7ee3413b/datapackage.json`).
