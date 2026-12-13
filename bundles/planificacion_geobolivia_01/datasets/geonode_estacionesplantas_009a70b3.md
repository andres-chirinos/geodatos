---
type: "Dataset"
title: "Estaciones de bombeo y compresión en el departamento de Tarija (2012)"
description: "Información geoespacial de las estaciones de bombeo y compresión que impulsan el petróleo dependiendo de la topografía por donde esta pase, las estaciones de compresión son utilizadas durante el transporte de gas ya que el gas al ser transportado pierde presión al recorrer grandes distancias, por t…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_estacionesplantas_009a70b3"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_estacionesplantas_009a70b3)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estacionesplantas_009a70b3/metadata.json"
    title: "Metadatos de geonode:estacionesplantas_009a70b3 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estacionesplantas_009a70b3/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estaciones de bombeo y compresión en el departamento de Tarija (2012)"
    alt_label:
      - "geonode:estacionesplantas_009a70b3"
      - "geodatosbolivia_planificacion_geobolivia_geonode_estacionesplantas_009a70b3"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_estacionesplantas_009a70b3/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2415
      sha256: "cc156bc38736767238a8146ad45f2bff679d66a28dfa18da3fa38fca4b27c740"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_estacionesplantas_009a70b3/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1872
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_estacionesplantas_009a70b3/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18215
      sha256: "38848b3d65e1555bb3ff9c01450775b7c2e2cdbb1ddb5f32742c2f2a57fe77da"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estacionesplantas_009a70b3/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estacionesplantas_009a70b3/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estacionesplantas_009a70b3/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.673917, -22.013494, -63.335227, -20.973529]
---

# Estaciones de bombeo y compresión en el departamento de Tarija (2012)

Información geoespacial de las estaciones de bombeo y compresión que impulsan el petróleo dependiendo de la topografía por donde esta pase, las estaciones de compresión son utilizadas durante el transporte de gas ya que el gas al ser transportado pierde presión al recorrer grandes distancias, por tanto para asegurar un flujo uniforme, el gas debe ser recomprimido en estaciones localizadas cada 60 a 80 Km. a lo largo de la ruta, en las ciudades de Yacuiba, Caraparí, Palos Blancos y Puerto Margarita, del departamento de Tarija. Esta información fue elaborada por el ministerio de Hidrocarburos a través del proyecto "Evaluación Ambiental Estratégica en Bolivia" que realizó la recopilación de información geográfica de fuentes primarias (SERNAP, INRA, ABT, etc) e información secundaria (Instituciones públicas y privadas).

## Ficha técnica

- **Capa original:** `geonode:estacionesplantas_009a70b3`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_estacionesplantas_009a70b3`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_estacionesplantas_009a70b3)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-63.673917, -22.013494, -63.335227, -20.973529]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estacionesplantas_009a70b3/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_estacionesplantas_009a70b3) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_estacionesplantas_009a70b3`).
[^metadata]: Metadatos de geonode:estacionesplantas_009a70b3 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estacionesplantas_009a70b3/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estacionesplantas_009a70b3/datapackage.json`).
