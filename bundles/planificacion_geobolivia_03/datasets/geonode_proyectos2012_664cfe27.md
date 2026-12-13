---
type: "Dataset"
title: "Proyectos financiados por el Fondo Nacional de Desarrollo Regional (2012)"
description: "Información geoespacial de la distribución de proyectos de desarrollo productivo y social enmarcados en la Bolivia Digna y Productiva del Plan Nacional de Desarrollo (PND). Establece una diferencia entre proyectos en ejecución y proyectos en cierre, de acuerdo a datos del Fondo Nacional de Desarrol…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_proyectos2012_664cfe27"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_proyectos2012_664cfe27)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos2012_664cfe27/metadata.json"
    title: "Metadatos de geonode:proyectos2012_664cfe27 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos2012_664cfe27/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyectos financiados por el Fondo Nacional de Desarrollo Regional (2012)"
    alt_label:
      - "geonode:proyectos2012_664cfe27"
      - "geodatosbolivia_planificacion_geobolivia_geonode_proyectos2012_664cfe27"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_proyectos2012_664cfe27/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14106
      sha256: "171db68ad592469c23f7378584a24e40b79e6df207bd76219584af35c08c14be"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_proyectos2012_664cfe27/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 51426
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_proyectos2012_664cfe27/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 31483
      sha256: "7f5710ae2c7c9c91f4df0207782849cfffc62799ae8b6eded29eef34a34371e6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos2012_664cfe27/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos2012_664cfe27/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos2012_664cfe27/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.192839, -21.695539, -57.797694, -10.828336]
---

# Proyectos financiados por el Fondo Nacional de Desarrollo Regional (2012)

Información geoespacial de la distribución de proyectos de desarrollo productivo y social enmarcados en la Bolivia Digna y Productiva del Plan Nacional de Desarrollo (PND). Establece una diferencia entre proyectos en ejecución y proyectos en cierre, de acuerdo a datos del Fondo Nacional de Desarrollo hasta el año 2012.

## Ficha técnica

- **Capa original:** `geonode:proyectos2012_664cfe27`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_proyectos2012_664cfe27`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_proyectos2012_664cfe27)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 106
- **Extensión WGS84:** `[-69.192839, -21.695539, -57.797694, -10.828336]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos2012_664cfe27/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_proyectos2012_664cfe27) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_proyectos2012_664cfe27`).
[^metadata]: Metadatos de geonode:proyectos2012_664cfe27 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos2012_664cfe27/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos2012_664cfe27/datapackage.json`).
