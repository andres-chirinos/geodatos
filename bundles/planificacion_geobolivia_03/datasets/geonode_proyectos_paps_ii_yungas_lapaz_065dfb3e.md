---
type: "Dataset"
title: "Proyectos PAPS II Yungas - La Paz FONADIN, Bolivia (2018)"
description: "Información geoespacial de localización de los 87 proyectos del \"Programa de Apoyo a la Política Sectorial para implementar la Estrategia Nacional de Desarrollo Integral con Coca\" (PAPS II) de las gestiones 2014 al 2018, en los municipios del Departamento de La Paz : Coroico, Coripata, Chulumani, I…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_proyectos_paps_ii_yungas_lapaz_065dfb3e"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_proyectos_paps_ii_yungas_lapaz_065dfb3e)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_paps_ii_yungas_lapaz_065dfb3e/metadata.json"
    title: "Metadatos de geonode:proyectos_paps_ii_yungas_lapaz_065dfb3e en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_paps_ii_yungas_lapaz_065dfb3e/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyectos PAPS II Yungas - La Paz FONADIN, Bolivia (2018)"
    alt_label:
      - "geonode:proyectos_paps_ii_yungas_lapaz_065dfb3e"
      - "geodatosbolivia_planificacion_geobolivia_geonode_proyectos_paps_ii_yungas_lapaz_065dfb3e"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_proyectos_paps_ii_yungas_lapaz_065dfb3e/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11825
      sha256: "f1ee97097f1777ec78212b211ed5a16d511e323e707c5e343c3e2bab96526fe4"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_proyectos_paps_ii_yungas_lapaz_065dfb3e/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 38029
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_proyectos_paps_ii_yungas_lapaz_065dfb3e/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26659
      sha256: "8a1aa00d43822f96115768da2afec095e2cae6691fc41037d024cb71d2fdfefe"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_paps_ii_yungas_lapaz_065dfb3e/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_paps_ii_yungas_lapaz_065dfb3e/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_paps_ii_yungas_lapaz_065dfb3e/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.110337, -16.839948, -66.999432, -15.559086]
---

# Proyectos PAPS II Yungas - La Paz FONADIN, Bolivia (2018)

Información geoespacial de localización de los 87 proyectos del "Programa de Apoyo a la Política Sectorial para implementar la Estrategia Nacional de Desarrollo Integral con Coca" (PAPS II) de las gestiones 2014 al 2018, en los municipios del Departamento de La Paz : Coroico, Coripata, Chulumani, Irupana, Yanacachi, Cajuata, Palos Blancos, Alto Beni, Caravani, La Asunta, Licoma y Mancomunidad Yungas, los proyectos están referidos a: Agua Potable, Café, Procesadora de Mango, Apícola, Aulas Educativas, Tinglado, etc.. , información obtenida del Fondo Nacional de Desarrollo Integral (FONADIN).

## Ficha técnica

- **Capa original:** `geonode:proyectos_paps_ii_yungas_lapaz_065dfb3e`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_proyectos_paps_ii_yungas_lapaz_065dfb3e`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_proyectos_paps_ii_yungas_lapaz_065dfb3e)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 87
- **Extensión WGS84:** `[-68.110337, -16.839948, -66.999432, -15.559086]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_paps_ii_yungas_lapaz_065dfb3e/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_proyectos_paps_ii_yungas_lapaz_065dfb3e) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_proyectos_paps_ii_yungas_lapaz_065dfb3e`).
[^metadata]: Metadatos de geonode:proyectos_paps_ii_yungas_lapaz_065dfb3e en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_paps_ii_yungas_lapaz_065dfb3e/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyectos_paps_ii_yungas_lapaz_065dfb3e/datapackage.json`).
