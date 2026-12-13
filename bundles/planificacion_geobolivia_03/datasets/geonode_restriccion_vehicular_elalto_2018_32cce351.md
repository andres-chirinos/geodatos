---
type: "Dataset"
title: "Restricción Vehicular Ciudad de El Alto, Bolivia (2018)"
description: "La restricción vehicular es una medida de gestión de las demanda de transporte usada para establecer prohibiciones a la circulación de diversas clases de vehículos, en cierto tiempo o en cierto lugar, y es utilizada principalmente dentro de las zonas urbanas o en situaciones de emergencia. El área…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_restriccion_vehicular_elalto_2018_32cce351"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_restriccion_vehicular_elalto_2018_32cce351)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_restriccion_vehicular_elalto_2018_32cce351/metadata.json"
    title: "Metadatos de geonode:restriccion_vehicular_elalto_2018_32cce351 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_restriccion_vehicular_elalto_2018_32cce351/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Restricción Vehicular Ciudad de El Alto, Bolivia (2018)"
    alt_label:
      - "geonode:restriccion_vehicular_elalto_2018_32cce351"
      - "geodatosbolivia_planificacion_geobolivia_geonode_restriccion_vehicular_elalto_2018_32cce351"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_restriccion_vehicular_elalto_2018_32cce351/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4178
      sha256: "883346b83a1bb2c665d208d7fc65d5628734299db41cab9ddc3383d2dbb3ea39"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_restriccion_vehicular_elalto_2018_32cce351/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4535
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_restriccion_vehicular_elalto_2018_32cce351/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17895
      sha256: "c79e6597e28003dd322cec7b792b4c6bc7ad0f909ed61664a27e0d8e35684347"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_restriccion_vehicular_elalto_2018_32cce351/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_restriccion_vehicular_elalto_2018_32cce351/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_restriccion_vehicular_elalto_2018_32cce351/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.174931, -16.521188, -68.153698, -16.488648]
---

# Restricción Vehicular Ciudad de El Alto, Bolivia (2018)

La restricción vehicular es una medida de gestión de las demanda de transporte usada para establecer prohibiciones a la circulación de diversas clases de vehículos, en cierto tiempo o en cierto lugar, y es utilizada principalmente dentro de las zonas urbanas o en situaciones de emergencia. El área de restricción vehicular comprende: Límites Plaza Ballivian, Av. Alfonso Ugarte, Plaza 16 de Julio, Av. Juan Pablo II, Cruz Papal, Av. de los Héroes, Av. Km7, Calle 5, Av. 6 de Marzo, Cruce Viacha, Av. Satélite, Av. Cívica, Faro Murillo, Av. Panorámica Sur, Ceja y Panorámica Norte. Rige de lunes a Viernes a partir de las 08:00 am hasta 20:00 pm. No ingresan las placas terminadas en: Lunes (1 - 2), Martes (3 - 4), Miércoles (5 - 6), Jueves (7 - 8) y Viernes (9 - 0). Se establecen las siguientes sanciones pecunarias al transporte y transito urbano, en caso de incumplimiento a la restricción vehicular establecida en el presente decreto municipal: Primera vez 70 Bolivianos, Segunda vez y siguientes 200 Bolivianos. La carga y descarga de transporte pesado a partir de 22:00 pm a 06:00 am. La restricción vehicular no será aplicable a los siguientes vehículos: 1. Vehículos de la Policía Nacional de Bolivia. 2. Vehículos destinados a Servicio de Salud. 3. Vehículos Diplomáticos. 4. Vehículos de uso oficial que estén en ejercicio de funciones. 5. Buses de transporte interdepartamental. 6. Vehículos de servicio privado de transporte urbano de pasajeros que cuenten con autorización expresa emitida por Secretaria Municipal de Movilidad Urbana Sostenible. 7. Vehículos destinados a la prensa que deberán estar plenamente identificados. 8. Vehículos del sistema municipal de transporte masivo (Waynabus, Micros, Colectivos y Buses). Dato obtenido del Gobierno Autónomo Municipal de El Alto y actualizado a febrero 2018.

## Ficha técnica

- **Capa original:** `geonode:restriccion_vehicular_elalto_2018_32cce351`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_restriccion_vehicular_elalto_2018_32cce351`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_restriccion_vehicular_elalto_2018_32cce351)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.174931, -16.521188, -68.153698, -16.488648]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_restriccion_vehicular_elalto_2018_32cce351/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_restriccion_vehicular_elalto_2018_32cce351) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_restriccion_vehicular_elalto_2018_32cce351`).
[^metadata]: Metadatos de geonode:restriccion_vehicular_elalto_2018_32cce351 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_restriccion_vehicular_elalto_2018_32cce351/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_restriccion_vehicular_elalto_2018_32cce351/datapackage.json`).
