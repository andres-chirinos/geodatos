---
type: "Dataset"
title: "Ríos limítrofes de Bolivia (2002)"
description: "Información geoespacial de los ríos limítrofes de Bolivia, mostrando su origen y su paso del mismo, en algunos casos estos ríos son límites entre departamentos, ciudades, localidades de Bolivia. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo en el…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_rioslimitrofes_c4449d61"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_rioslimitrofes_c4449d61)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rioslimitrofes_c4449d61/metadata.json"
    title: "Metadatos de geonode:rioslimitrofes_c4449d61 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rioslimitrofes_c4449d61/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ríos limítrofes de Bolivia (2002)"
    alt_label:
      - "geonode:rioslimitrofes_c4449d61"
      - "geodatosbolivia_planificacion_geobolivia_geonode_rioslimitrofes_c4449d61"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_rioslimitrofes_c4449d61/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2523599
      sha256: "01729a0a85a617293c7638c25b70ae6874f8b7263a85e4633b36b868ecaf876f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_rioslimitrofes_c4449d61/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5592495
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_rioslimitrofes_c4449d61/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 343132
      sha256: "9c211720c1d396758242cb78c36fcfd79877aa525c0dce460561945ce3493606"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rioslimitrofes_c4449d61/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rioslimitrofes_c4449d61/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rioslimitrofes_c4449d61/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.572585, -22.90803, -57.221811, -9.65461]
---

# Ríos limítrofes de Bolivia (2002)

Información geoespacial de los ríos limítrofes de Bolivia, mostrando su origen y su paso del mismo, en algunos casos estos ríos son límites entre departamentos, ciudades, localidades de Bolivia. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:rioslimitrofes_c4449d61`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_rioslimitrofes_c4449d61`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_rioslimitrofes_c4449d61)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 940
- **Extensión WGS84:** `[-69.572585, -22.90803, -57.221811, -9.65461]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rioslimitrofes_c4449d61/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_rioslimitrofes_c4449d61) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_rioslimitrofes_c4449d61`).
[^metadata]: Metadatos de geonode:rioslimitrofes_c4449d61 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rioslimitrofes_c4449d61/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rioslimitrofes_c4449d61/datapackage.json`).
