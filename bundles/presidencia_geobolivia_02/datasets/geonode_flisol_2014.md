---
type: "Dataset"
title: "Sedes FLISOL (Festival Latinoamericano de Instalación de Software Libre), 2014"
description: "El FLISOL (Festival Latinoamericano de Instalación de Software Libre) es el evento de difusión de Software Libre más grande del mundo hispanohablante. Se realiza desde el año 2005 y su principal objetivo es promover el uso del software libre, dando a conocer su filosofía, sus alcances, avances y de…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_flisol_2014"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_flisol_2014)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_flisol_2014/metadata.json"
    title: "Metadatos de geonode:flisol_2014 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_flisol_2014/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Sedes FLISOL (Festival Latinoamericano de Instalación de Software Libre), 2014"
    alt_label:
      - "geonode:flisol_2014"
      - "geodatosbolivia_presidencia_geobolivia_geonode_flisol_2014"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_flisol_2014/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3278
      sha256: "1014a335ddabe2fc0b675a221667329b3fbee3898dcd5d38ada3e0f86ed92b5d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_flisol_2014/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3451
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_flisol_2014/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17977
      sha256: "48cab3f7df3cde92f3fe359ecc369683e17b7e0384cd9823f46dffa8cc71077b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_flisol_2014/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_flisol_2014/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_flisol_2014/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.197291, -21.545643, -63.195163, -14.811688]
---

# Sedes FLISOL (Festival Latinoamericano de Instalación de Software Libre), 2014

El FLISOL (Festival Latinoamericano de Instalación de Software Libre) es el evento de difusión de Software Libre más grande del mundo hispanohablante. Se realiza desde el año 2005 y su principal objetivo es promover el uso del software libre, dando a conocer su filosofía, sus alcances, avances y desarrollo al público en general.  La presente información es dar a conocer la localización de las principales sedes de el FLISOL (Festival Latinoamericano de Instalación de Software Libre) en territorio boliviano, evento realizado en año 2014.

## Ficha técnica

- **Capa original:** `geonode:flisol_2014`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_flisol_2014`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_flisol_2014)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12
- **Extensión WGS84:** `[-68.197291, -21.545643, -63.195163, -14.811688]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_flisol_2014/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_flisol_2014) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_flisol_2014`).
[^metadata]: Metadatos de geonode:flisol_2014 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_flisol_2014/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_flisol_2014/datapackage.json`).
