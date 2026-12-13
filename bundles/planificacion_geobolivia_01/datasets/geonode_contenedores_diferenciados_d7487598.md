---
type: "Dataset"
title: "Contenedores Diferenciados"
description: "Información geoespacial de la localización de los Contenedores Diferenciados, distribuidos en la ciudad de La Paz. Dato obtenido del geoportal IDE La Paz en fecha octubre del 2022."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_contenedores_diferenciados_d7487598"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_contenedores_diferenciados_d7487598)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_contenedores_diferenciados_d7487598/metadata.json"
    title: "Metadatos de geonode:contenedores_diferenciados_d7487598 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_contenedores_diferenciados_d7487598/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Contenedores Diferenciados"
    alt_label:
      - "geonode:contenedores_diferenciados_d7487598"
      - "geodatosbolivia_planificacion_geobolivia_geonode_contenedores_diferenciados_d7487598"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_contenedores_diferenciados_d7487598/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6939
      sha256: "223e38872665c61829adabffc0bf4ac812f2995574bebaf53643303aba63c411"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_contenedores_diferenciados_d7487598/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 20725
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_contenedores_diferenciados_d7487598/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20193
      sha256: "dbf39bf8c1b6e82391bf55e63eda9bb61386d2e943e501e2463f274463cf311c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_contenedores_diferenciados_d7487598/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_contenedores_diferenciados_d7487598/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_contenedores_diferenciados_d7487598/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.165061, -16.565656, -68.06001, -16.455792]
---

# Contenedores Diferenciados

Información geoespacial de la localización de los Contenedores Diferenciados, distribuidos en la ciudad de La Paz. Dato obtenido del geoportal IDE La Paz en fecha octubre del 2022.

## Ficha técnica

- **Capa original:** `geonode:contenedores_diferenciados_d7487598`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_contenedores_diferenciados_d7487598`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_contenedores_diferenciados_d7487598)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 75
- **Extensión WGS84:** `[-68.165061, -16.565656, -68.06001, -16.455792]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_contenedores_diferenciados_d7487598/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_contenedores_diferenciados_d7487598) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_contenedores_diferenciados_d7487598`).
[^metadata]: Metadatos de geonode:contenedores_diferenciados_d7487598 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_contenedores_diferenciados_d7487598/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_contenedores_diferenciados_d7487598/datapackage.json`).
