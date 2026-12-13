---
type: "Dataset"
title: "Iglesias Municipio El Alto (2015)"
description: "La información geográfica muestra la ubicación y característica de las Iglesias del Municipio del El Alto, con sistema de referencia WGS 84, proyección UTM Zona 19 Sur a escala 1:1000. Obtenida a través de relevamiento de campo. Información proporcionada del Atlas Geográfico del Municipio de El Alt…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_iglesias_9388afc2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_elalto_iglesias_9388afc2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_iglesias_9388afc2/metadata.json"
    title: "Metadatos de geonode:elalto_iglesias_9388afc2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_iglesias_9388afc2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Iglesias Municipio El Alto (2015)"
    alt_label:
      - "geonode:elalto_iglesias_9388afc2"
      - "geodatosbolivia_planificacion_geobolivia_geonode_elalto_iglesias_9388afc2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_iglesias_9388afc2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 20244
      sha256: "bd87541bdcb56b3362b77fb585615c243d9f5f6a877e082c1c2b40a18601d79f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_iglesias_9388afc2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 59985
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_iglesias_9388afc2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 29019
      sha256: "3e5605992ae31ebbb1fffb7057921043b8226ef12d748560e7f3dce2e540ee0d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_iglesias_9388afc2/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_iglesias_9388afc2/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_iglesias_9388afc2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.252938, -16.568166, -68.15124, -16.464527]
---

# Iglesias Municipio El Alto (2015)

La información geográfica muestra la ubicación y característica de las Iglesias del Municipio del El Alto, con sistema de referencia WGS 84, proyección UTM Zona 19 Sur a escala 1:1000. Obtenida a través de relevamiento de campo. Información proporcionada del Atlas Geográfico del Municipio de El Alto gestión 2015.

## Ficha técnica

- **Capa original:** `geonode:elalto_iglesias_9388afc2`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_elalto_iglesias_9388afc2`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_iglesias_9388afc2)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 75
- **Extensión WGS84:** `[-68.252938, -16.568166, -68.15124, -16.464527]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_iglesias_9388afc2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_elalto_iglesias_9388afc2) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_iglesias_9388afc2`).
[^metadata]: Metadatos de geonode:elalto_iglesias_9388afc2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_iglesias_9388afc2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_iglesias_9388afc2/datapackage.json`).
