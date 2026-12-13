---
type: "Dataset"
title: "Proyectos Planes Directores de Cuencas, Bolivia (2018)"
description: "Información geoespacial de las 7 cuencas de los Planes Directores a nivel Bolivia. El agua como recurso estratégico, depende del manejo sustentable que se desarrolle dentro una cuenca. Ahora bien, la complejidad y heterogeneidad de las cuencas debe establecer nuevos mecanismos de planificación y ge…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_proyecto_cuencas_planes_directores_17dc9738"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_proyecto_cuencas_planes_directores_17dc9738)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyecto_cuencas_planes_directores_17dc9738/metadata.json"
    title: "Metadatos de geonode:proyecto_cuencas_planes_directores_17dc9738 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyecto_cuencas_planes_directores_17dc9738/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyectos Planes Directores de Cuencas, Bolivia (2018)"
    alt_label:
      - "geonode:proyecto_cuencas_planes_directores_17dc9738"
      - "geodatosbolivia_planificacion_geobolivia_geonode_proyecto_cuencas_planes_directores_17dc9738"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_proyecto_cuencas_planes_directores_17dc9738/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2527276
      sha256: "2bca748a712cc25cb61c7b36f78c0cfe980fd7a5020048d1d83a55e0f97393be"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_proyecto_cuencas_planes_directores_17dc9738/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6181344
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_proyecto_cuencas_planes_directores_17dc9738/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 267138
      sha256: "12f3d82d7d4da4e0db6fe9980734a7e18d2ff3857bc8783fbaf43651b6ef8f3d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyecto_cuencas_planes_directores_17dc9738/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyecto_cuencas_planes_directores_17dc9738/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyecto_cuencas_planes_directores_17dc9738/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.231555, -22.062101, -62.472788, -15.924169]
---

# Proyectos Planes Directores de Cuencas, Bolivia (2018)

Información geoespacial de las 7 cuencas de los Planes Directores a nivel Bolivia. El agua como recurso estratégico, depende del manejo sustentable que se desarrolle dentro una cuenca. Ahora bien, la complejidad y heterogeneidad de las cuencas debe establecer nuevos mecanismos de planificación y gestión, en este sentido los Planes Directores de Cuencas (PDCs), permite abordar esta situación desde una perspectiva más integral. Escala 1:100.000.

## Ficha técnica

- **Capa original:** `geonode:proyecto_cuencas_planes_directores_17dc9738`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_proyecto_cuencas_planes_directores_17dc9738`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_proyecto_cuencas_planes_directores_17dc9738)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-69.231555, -22.062101, -62.472788, -15.924169]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyecto_cuencas_planes_directores_17dc9738/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_proyecto_cuencas_planes_directores_17dc9738) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_proyecto_cuencas_planes_directores_17dc9738`).
[^metadata]: Metadatos de geonode:proyecto_cuencas_planes_directores_17dc9738 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyecto_cuencas_planes_directores_17dc9738/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyecto_cuencas_planes_directores_17dc9738/datapackage.json`).
