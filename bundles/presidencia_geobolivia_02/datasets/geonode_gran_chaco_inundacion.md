---
type: "Dataset"
title: "Mapa de amenaza de inundación de la macroregión del Chaco Boliviano_ 2006"
description: "El mapa muestra el grado de amenaza por inundaciones en la región chaqueña, entendiendo inundación por la invasión de aguas en áreas normalmente secas, debido a precipitaciones abundantes , cambios de cursos de los ríos u otros. Trabajando sobre el mapa geomorfológico se identificaron las unidades…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_inundacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_inundacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_inundacion/metadata.json"
    title: "Metadatos de geonode:gran_chaco_inundacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_inundacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de amenaza de inundación de la macroregión del Chaco Boliviano_ 2006"
    alt_label:
      - "geonode:gran_chaco_inundacion"
      - "geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_inundacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_inundacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 223341
      sha256: "f7cb9cd025ae8c54e1ca2336be6f9c3e640db6c5f4d5e9ccde270040d70352cb"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_inundacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 757620
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_inundacion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 214428
      sha256: "8856d2362b665c5bb23b54c03aee4660d5b8f120d15d00bb19d30b0d7cfaf8f8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_inundacion/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_inundacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_inundacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.440371, -22.33772, -58.77313, -18.008285]
---

# Mapa de amenaza de inundación de la macroregión del Chaco Boliviano_ 2006

El mapa muestra el grado de amenaza por inundaciones en la región chaqueña, entendiendo inundación por la invasión de aguas en áreas normalmente secas, debido a precipitaciones abundantes , cambios de cursos de los ríos u otros. Trabajando sobre el mapa geomorfológico se identificaron las unidades con mayor frecuencia de inundación, además de su coincidencia con la hidrografía y tipo de cuenca, determinando 5 categorías: muy alta, alta, media, baja y muy baja.Elaborado por el proyecto "Plan de ordenamiento territorial del chaco boliviano" (PLANCHACO) en el año 2006, producto del esfuerzo del Estado Boliviano, a través del Ministerio de Planificación del Desarrollo, mediante el Viceministerio de Planificación Territorial y Medio Ambiente en coordinación con la Mancomunidad de Municipios del Chaco Boliviano (MANCHABOL) con el apoyo financiero del PNUD.

## Ficha técnica

- **Capa original:** `geonode:gran_chaco_inundacion`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_inundacion`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_inundacion)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 398
- **Extensión WGS84:** `[-64.440371, -22.33772, -58.77313, -18.008285]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_inundacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_inundacion) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_inundacion`).
[^metadata]: Metadatos de geonode:gran_chaco_inundacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_inundacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_inundacion/datapackage.json`).
