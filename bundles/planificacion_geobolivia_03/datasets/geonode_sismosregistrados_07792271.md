---
type: "Dataset"
title: "Grados de intensidad sísmica en la escala de Richter, Bolivia (2002)"
description: "Información geoespacial de la intensidad sísmica de los epicentros en cinco categorías y se representan por asteriscos según su intensidad (mayor a menor grado) y la profundidad de acuerdo a la escala de Richter registrados por el observatorio de San Calixto. Elaborado por la Unidad de Ordenamiento…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_sismosregistrados_07792271"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_sismosregistrados_07792271)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sismosregistrados_07792271/metadata.json"
    title: "Metadatos de geonode:sismosregistrados_07792271 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sismosregistrados_07792271/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Grados de intensidad sísmica en la escala de Richter, Bolivia (2002)"
    alt_label:
      - "geonode:sismosregistrados_07792271"
      - "geodatosbolivia_planificacion_geobolivia_geonode_sismosregistrados_07792271"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_sismosregistrados_07792271/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4088
      sha256: "bc5be02d7c708eeb965adf617067069028b7173b3351ce92f95640e5646d734b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_sismosregistrados_07792271/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11428
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_sismosregistrados_07792271/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21394
      sha256: "c575b5bf0575e9f2180967ca2de99c68730c876b60bd888be568c6767c30c1f0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sismosregistrados_07792271/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sismosregistrados_07792271/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sismosregistrados_07792271/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.598068, -22.693178, -61.101224, -15.216383]
---

# Grados de intensidad sísmica en la escala de Richter, Bolivia (2002)

Información geoespacial de la intensidad sísmica de los epicentros en cinco categorías y se representan por asteriscos según su intensidad (mayor a menor grado) y la profundidad de acuerdo a la escala de Richter registrados por el observatorio de San Calixto. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:sismosregistrados_07792271`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_sismosregistrados_07792271`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_sismosregistrados_07792271)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 49
- **Extensión WGS84:** `[-68.598068, -22.693178, -61.101224, -15.216383]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sismosregistrados_07792271/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_sismosregistrados_07792271) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_sismosregistrados_07792271`).
[^metadata]: Metadatos de geonode:sismosregistrados_07792271 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sismosregistrados_07792271/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sismosregistrados_07792271/datapackage.json`).
