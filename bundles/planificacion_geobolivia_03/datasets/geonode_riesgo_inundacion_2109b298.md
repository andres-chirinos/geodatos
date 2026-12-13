---
type: "Dataset"
title: "Riesgo de inundación en el departamento de Santa Cruz (2011)"
description: "Información geoespacial del riesgo de inundación, que como resultado de lluvias intensas o continuas, al sobrepasar la capacidad de retención del suelo y de los cauces, se producen desbordes e inundación de terrenos planos adyacentes a los cursos del agua, las inundaciones se presentan ocasionalmen…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_inundacion_2109b298"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_riesgo_inundacion_2109b298)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_inundacion_2109b298/metadata.json"
    title: "Metadatos de geonode:riesgo_inundacion_2109b298 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_inundacion_2109b298/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Riesgo de inundación en el departamento de Santa Cruz (2011)"
    alt_label:
      - "geonode:riesgo_inundacion_2109b298"
      - "geodatosbolivia_planificacion_geobolivia_geonode_riesgo_inundacion_2109b298"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_inundacion_2109b298/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2508041
      sha256: "7709bed8aec9c139e8e40087d3d0b1908ed42ae3ddf01a19b93802ddeed94679"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_inundacion_2109b298/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15866052
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_inundacion_2109b298/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1024619
      sha256: "93319b7fae63af259f2af7cb1b580c51063d57eb56d3f56cabf4ff9d47778230"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_inundacion_2109b298/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_inundacion_2109b298/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_inundacion_2109b298/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.841335, -20.445272, -57.696711, -13.488571]
---

# Riesgo de inundación en el departamento de Santa Cruz (2011)

Información geoespacial del riesgo de inundación, que como resultado de lluvias intensas o continuas, al sobrepasar la capacidad de retención del suelo y de los cauces, se producen desbordes e inundación de terrenos planos adyacentes a los cursos del agua, las inundaciones se presentan ocasionalmente en los ríos de la cordillera Oriental en los municipios de Saipina (Río Comarapa), Comarapa (Chorro Negro Arriba), Vallegrande (La Ciénaga). Elaborado por el Plan de Ordenamiento Territorial en el Departamento de Santa Cruz en el año 2011 a escala 1:100000.

## Ficha técnica

- **Capa original:** `geonode:riesgo_inundacion_2109b298`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_riesgo_inundacion_2109b298`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_inundacion_2109b298)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1892
- **Extensión WGS84:** `[-64.841335, -20.445272, -57.696711, -13.488571]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_inundacion_2109b298/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_riesgo_inundacion_2109b298) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_inundacion_2109b298`).
[^metadata]: Metadatos de geonode:riesgo_inundacion_2109b298 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_inundacion_2109b298/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_inundacion_2109b298/datapackage.json`).
