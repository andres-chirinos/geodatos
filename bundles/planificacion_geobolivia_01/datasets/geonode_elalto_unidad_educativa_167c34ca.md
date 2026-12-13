---
type: "Dataset"
title: "Unidades Educativas del Municipio El Alto (2015)"
description: "La información geográfica muestra la ubicación y características de las Unidades Educativas del Municipio de El Alto, con sistema de referencia WGS 84, proyección UTM Zona 19 Sur a escala 1:1000. Obtenida a través de relevamiento de campo. Información proporcionada del Atlas Geográfico del Municipi…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_unidad_educativa_167c34ca"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_elalto_unidad_educativa_167c34ca)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_unidad_educativa_167c34ca/metadata.json"
    title: "Metadatos de geonode:elalto_unidad_educativa_167c34ca en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_unidad_educativa_167c34ca/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Unidades Educativas del Municipio El Alto (2015)"
    alt_label:
      - "geonode:elalto_unidad_educativa_167c34ca"
      - "geodatosbolivia_planificacion_geobolivia_geonode_elalto_unidad_educativa_167c34ca"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_unidad_educativa_167c34ca/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 23112
      sha256: "7fd07bbdcc0880abcd1a12245c1aa394beeecf3a835155f1579b5e6aba01b777"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_unidad_educativa_167c34ca/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 100087
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_unidad_educativa_167c34ca/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 31087
      sha256: "5b427cef788213ef0ae17a6b78077eedac1f27b3ca7c8617a0d662ff97279397"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_unidad_educativa_167c34ca/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_unidad_educativa_167c34ca/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_unidad_educativa_167c34ca/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.303192, -16.63578, -68.14197, -16.455817]
---

# Unidades Educativas del Municipio El Alto (2015)

La información geográfica muestra la ubicación y características de las Unidades Educativas del Municipio de El Alto, con sistema de referencia WGS 84, proyección UTM Zona 19 Sur a escala 1:1000. Obtenida a través de relevamiento de campo. Información proporcionada del Atlas Geográfico del Municipio de El Alto gestión 2015.

## Ficha técnica

- **Capa original:** `geonode:elalto_unidad_educativa_167c34ca`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_elalto_unidad_educativa_167c34ca`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_unidad_educativa_167c34ca)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 259
- **Extensión WGS84:** `[-68.303192, -16.63578, -68.14197, -16.455817]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_unidad_educativa_167c34ca/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_elalto_unidad_educativa_167c34ca) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_unidad_educativa_167c34ca`).
[^metadata]: Metadatos de geonode:elalto_unidad_educativa_167c34ca en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_unidad_educativa_167c34ca/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_unidad_educativa_167c34ca/datapackage.json`).
