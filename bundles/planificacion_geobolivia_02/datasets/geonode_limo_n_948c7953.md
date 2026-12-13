---
type: "Dataset"
title: "Producción de Limón en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se ubican en las zonas de la Amazonia, los Yungas del Norte y los Valles Cerrados del Departamento. La zona de mayor producción potencial se ubica entre el norte, sur, este y sur-este de la zona de los Yungas del Norte. Otra zona importante esta ubicada al…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_limo_n_948c7953"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_limo_n_948c7953)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limo_n_948c7953/metadata.json"
    title: "Metadatos de geonode:limo_n_948c7953 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limo_n_948c7953/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Limón en el Departamento de La Paz"
    alt_label:
      - "geonode:limo_n_948c7953"
      - "geodatosbolivia_planificacion_geobolivia_geonode_limo_n_948c7953"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_limo_n_948c7953/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 643073
      sha256: "47c90da114fa26d5576c72a25eb40e1b3d504a74d3a55839aa61294e89144351"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_limo_n_948c7953/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1723607
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_limo_n_948c7953/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 115258
      sha256: "716c609101c970588ebfc06832f2cdd8d4d3609bf8af9e4144afe033f08d04ed"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limo_n_948c7953/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limo_n_948c7953/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limo_n_948c7953/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.115222, -17.312575, -66.732113, -11.849681]
---

# Producción de Limón en el Departamento de La Paz

Las zonas de producción de este cultivo se ubican en las zonas de la Amazonia, los Yungas del Norte y los Valles Cerrados del Departamento. La zona de mayor producción potencial se ubica entre el norte, sur, este y sur-este de la zona de los Yungas del Norte. Otra zona importante esta ubicada al sur-este de la zona de los Valles Cerrados. Los municipios de Cajuata, Palos Blancos, Alto Beni, Guanay, Irupana, Caranavi y La Asunta son los municipios con mayor producción de limón en el departamento con el 91% en conjunto. Los municipios de Cajuata, Palos Blancos y Alto Beni tienen una producción sobresaliente llegando a ser el 69% de la producción.

## Ficha técnica

- **Capa original:** `geonode:limo_n_948c7953`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_limo_n_948c7953`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_limo_n_948c7953)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 25
- **Extensión WGS84:** `[-69.115222, -17.312575, -66.732113, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limo_n_948c7953/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_limo_n_948c7953) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_limo_n_948c7953`).
[^metadata]: Metadatos de geonode:limo_n_948c7953 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limo_n_948c7953/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limo_n_948c7953/datapackage.json`).
