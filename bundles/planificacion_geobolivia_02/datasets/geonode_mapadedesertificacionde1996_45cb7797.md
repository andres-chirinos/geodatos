---
type: "Dataset"
title: "Desertificación de suelos en Bolivia (1996)"
description: "Información geoespacial de los niveles de degradación de los recursos de la tierra clasificando en seis clases que van desde indice de desertificación grave a baja, comprende a la Cordillera Occidental o volcánica, Altiplano, Cordillera Oriental, Serranía del Subandino y la Llanura Chaqueña. Elabor…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mapadedesertificacionde1996_45cb7797"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mapadedesertificacionde1996_45cb7797)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mapadedesertificacionde1996_45cb7797/metadata.json"
    title: "Metadatos de geonode:mapadedesertificacionde1996_45cb7797 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mapadedesertificacionde1996_45cb7797/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Desertificación de suelos en Bolivia (1996)"
    alt_label:
      - "geonode:mapadedesertificacionde1996_45cb7797"
      - "geodatosbolivia_planificacion_geobolivia_geonode_mapadedesertificacionde1996_45cb7797"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mapadedesertificacionde1996_45cb7797/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 338369
      sha256: "49b08c3b9bf8d8fdd9c175a8d96b456eb30a5a308846f49fd11bce362ad935e4"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mapadedesertificacionde1996_45cb7797/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1024467
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mapadedesertificacionde1996_45cb7797/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 176109
      sha256: "0ef3a3fd4be985500b7b2505ff7b75da4240caedad5ab463b30ec18b5402ab65"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mapadedesertificacionde1996_45cb7797/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mapadedesertificacionde1996_45cb7797/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mapadedesertificacionde1996_45cb7797/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.040303, -22.91797, -57.697823, -14.236492]
---

# Desertificación de suelos en Bolivia (1996)

Información geoespacial de los niveles de degradación de los recursos de la tierra clasificando en seis clases que van desde indice de desertificación grave a baja, comprende a la Cordillera Occidental o volcánica, Altiplano, Cordillera Oriental, Serranía del Subandino y la Llanura Chaqueña. Elaborado por el Ministerio de Planificación del Desarrollo en el año 1996 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:mapadedesertificacionde1996_45cb7797`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_mapadedesertificacionde1996_45cb7797`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mapadedesertificacionde1996_45cb7797)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 121
- **Extensión WGS84:** `[-70.040303, -22.91797, -57.697823, -14.236492]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mapadedesertificacionde1996_45cb7797/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mapadedesertificacionde1996_45cb7797) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mapadedesertificacionde1996_45cb7797`).
[^metadata]: Metadatos de geonode:mapadedesertificacionde1996_45cb7797 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mapadedesertificacionde1996_45cb7797/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mapadedesertificacionde1996_45cb7797/datapackage.json`).
