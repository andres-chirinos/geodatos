---
type: "Dataset"
title: "Mapa de erosión de la macroregión del Chaco Boliviano_ 2006"
description: "El mapa muestra los procesos erosivos ligados a los morfológicos del chaco boliviano,es decir la cantidad de suelo que ha sido removido de la superficie de la tierra. Combinando el grado y tipo de erosión se definen 13 unidades de erosión que van desde ninguna, surcos, carcavas o laminar.Elaborado…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_erosion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_erosion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_erosion/metadata.json"
    title: "Metadatos de geonode:gran_chaco_erosion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_erosion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de erosión de la macroregión del Chaco Boliviano_ 2006"
    alt_label:
      - "geonode:gran_chaco_erosion"
      - "geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_erosion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_erosion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1417544
      sha256: "abcd59af5dc9286c3e8dcc6b614ce774b982d76d8f903c23d42129860db5c7a6"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_erosion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5313793
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_erosion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 576210
      sha256: "7bf69ebf747fcc49890b50ad4840d0c3d3d2422d37f2968939c6f7c8654f06ad"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_erosion/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_erosion/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_erosion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.441418, -22.338207, -58.773683, -18.00804]
---

# Mapa de erosión de la macroregión del Chaco Boliviano_ 2006

El mapa muestra los procesos erosivos ligados a los morfológicos del chaco boliviano,es decir la cantidad de suelo que ha sido removido de la superficie de la tierra. Combinando el grado y tipo de erosión se definen 13 unidades de erosión que van desde ninguna, surcos, carcavas o laminar.Elaborado por el proyecto "Plan de ordenamiento territorial del chaco boliviano" (PLANCHACO) en el año 2006, producto del esfuerzo del Estado Boliviano, a través del Ministerio de Planificación del Desarrollo, mediante el Viceministerio de Planificación Territorial y Medio Ambiente en coordinación con la Mancomunidad de Municipios del Chaco Boliviano (MANCHABOL) con el apoyo financiero del PNUD.

## Ficha técnica

- **Capa original:** `geonode:gran_chaco_erosion`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_erosion`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_erosion)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1370
- **Extensión WGS84:** `[-64.441418, -22.338207, -58.773683, -18.00804]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_erosion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_erosion) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_erosion`).
[^metadata]: Metadatos de geonode:gran_chaco_erosion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_erosion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_erosion/datapackage.json`).
