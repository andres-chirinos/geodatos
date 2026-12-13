---
type: "Dataset"
title: "Centro de Recursos Pedagógicos (CRP) del Municipio El Alto (2015)"
description: "La información geográfica muestra la ubicación y características de los Centro de Recursos Pedagógicos (CRP) del Municipio de El Alto, con sistema de referencia WGS 84, proyección UTM Zona 19 Sur a escala 1:1000. Obtenida a través de relevamiento de campo. Información proporcionada del Atlas Geográ…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_centro_pedagogico_b5e310e6"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_elalto_centro_pedagogico_b5e310e6)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_centro_pedagogico_b5e310e6/metadata.json"
    title: "Metadatos de geonode:elalto_centro_pedagogico_b5e310e6 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_centro_pedagogico_b5e310e6/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centro de Recursos Pedagógicos (CRP) del Municipio El Alto (2015)"
    alt_label:
      - "geonode:elalto_centro_pedagogico_b5e310e6"
      - "geodatosbolivia_planificacion_geobolivia_geonode_elalto_centro_pedagogico_b5e310e6"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_centro_pedagogico_b5e310e6/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6965
      sha256: "2180704be56ab874117e85b56fce323374cf45d8838b4053b8b51249e839f0da"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_centro_pedagogico_b5e310e6/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8981
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_centro_pedagogico_b5e310e6/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20741
      sha256: "45eb3e0f33d1163c2dd639e007a40c4648c46485314034ac8a7e976dbab2a131"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_centro_pedagogico_b5e310e6/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_centro_pedagogico_b5e310e6/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_centro_pedagogico_b5e310e6/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.22446, -16.54681, -68.153172, -16.493276]
---

# Centro de Recursos Pedagógicos (CRP) del Municipio El Alto (2015)

La información geográfica muestra la ubicación y características de los Centro de Recursos Pedagógicos (CRP) del Municipio de El Alto, con sistema de referencia WGS 84, proyección UTM Zona 19 Sur a escala 1:1000. Obtenida a través de relevamiento de campo. Información proporcionada del Atlas Geográfico del Municipio de El Alto gestión 2015.

## Ficha técnica

- **Capa original:** `geonode:elalto_centro_pedagogico_b5e310e6`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_elalto_centro_pedagogico_b5e310e6`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_centro_pedagogico_b5e310e6)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-68.22446, -16.54681, -68.153172, -16.493276]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_centro_pedagogico_b5e310e6/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_elalto_centro_pedagogico_b5e310e6) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_centro_pedagogico_b5e310e6`).
[^metadata]: Metadatos de geonode:elalto_centro_pedagogico_b5e310e6 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_centro_pedagogico_b5e310e6/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_centro_pedagogico_b5e310e6/datapackage.json`).
