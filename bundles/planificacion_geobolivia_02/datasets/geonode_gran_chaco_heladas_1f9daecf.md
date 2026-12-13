---
type: "Dataset"
title: "Amenaza de heladas de la macrorregión del Chaco Boliviano (2006)"
description: "Información geoespacial del grado de amenaza a heladas en la región chaqueña, entendiendo por helada aquellas temperaturas a 0 grados o por debajo de esa temperatura,induciendo la probabilidad de ocurrencia de este fenómeno en base a una relación entre helada y altura, generando 5 clases de amenaza…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_gran_chaco_heladas_1f9daecf"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_gran_chaco_heladas_1f9daecf)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gran_chaco_heladas_1f9daecf/metadata.json"
    title: "Metadatos de geonode:gran_chaco_heladas_1f9daecf en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gran_chaco_heladas_1f9daecf/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Amenaza de heladas de la macrorregión del Chaco Boliviano (2006)"
    alt_label:
      - "geonode:gran_chaco_heladas_1f9daecf"
      - "geodatosbolivia_planificacion_geobolivia_geonode_gran_chaco_heladas_1f9daecf"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_gran_chaco_heladas_1f9daecf/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1321915
      sha256: "3e1b8663baa56be9197185379491c715cc643051fb888b60bd6d02b7232dc729"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_gran_chaco_heladas_1f9daecf/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5025580
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_gran_chaco_heladas_1f9daecf/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 424111
      sha256: "0e1c80de87b0903a7b53f983416f3847f660ef9135bd02c60b216ec47c0da8a8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gran_chaco_heladas_1f9daecf/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gran_chaco_heladas_1f9daecf/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gran_chaco_heladas_1f9daecf/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.440655, -22.338129, -58.775032, -18.008258]
---

# Amenaza de heladas de la macrorregión del Chaco Boliviano (2006)

Información geoespacial del grado de amenaza a heladas en la región chaqueña, entendiendo por helada aquellas temperaturas a 0 grados o por debajo de esa temperatura,induciendo la probabilidad de ocurrencia de este fenómeno en base a una relación entre helada y altura, generando 5 clases de amenaza: muy alta, alta, media, baja y muy baja.\\nElaborado por el proyecto "Plan de ordenamiento territorial del chaco boliviano" (PLANCHACO) en el año 2006, producto del esfuerzo del Estado Boliviano, a través del Ministerio de Planificación del Desarrollo, mediante el Viceministerio de Planificación Territorial y Medio Ambiente en coordinación con la Mancomunidad de Municipios del Chaco Boliviano (MANCHABOL) con el apoyo financiero del PNUD.

## Ficha técnica

- **Capa original:** `geonode:gran_chaco_heladas_1f9daecf`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_gran_chaco_heladas_1f9daecf`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_gran_chaco_heladas_1f9daecf)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4508
- **Extensión WGS84:** `[-64.440655, -22.338129, -58.775032, -18.008258]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gran_chaco_heladas_1f9daecf/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_gran_chaco_heladas_1f9daecf) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_gran_chaco_heladas_1f9daecf`).
[^metadata]: Metadatos de geonode:gran_chaco_heladas_1f9daecf en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gran_chaco_heladas_1f9daecf/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gran_chaco_heladas_1f9daecf/datapackage.json`).
