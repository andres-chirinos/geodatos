---
type: "Dataset"
title: "Sedes FLISOL (Festival Latinoamericano de Instalación de Software Libre) (2014)"
description: "El FLISOL (Festival Latinoamericano de Instalación de Software Libre) es el evento de difusión de Software Libre más grande del mundo hispanohablante. Se realiza desde el año 2005 y su principal objetivo es promover el uso del software libre, dando a conocer su filosofía, sus alcances, avances y de…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_flisol_2014_84a6919e"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_flisol_2014_84a6919e)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_flisol_2014_84a6919e/metadata.json"
    title: "Metadatos de geonode:flisol_2014_84a6919e en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_flisol_2014_84a6919e/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Sedes FLISOL (Festival Latinoamericano de Instalación de Software Libre) (2014)"
    alt_label:
      - "geonode:flisol_2014_84a6919e"
      - "geodatosbolivia_planificacion_geobolivia_geonode_flisol_2014_84a6919e"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_flisol_2014_84a6919e/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3397
      sha256: "d082283956179f5ddc66a3045c139e117067f77bb79e9c91022343877ef86679"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_flisol_2014_84a6919e/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3610
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_flisol_2014_84a6919e/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17977
      sha256: "48cab3f7df3cde92f3fe359ecc369683e17b7e0384cd9823f46dffa8cc71077b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_flisol_2014_84a6919e/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_flisol_2014_84a6919e/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_flisol_2014_84a6919e/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.197291, -21.545643, -63.195163, -14.811688]
---

# Sedes FLISOL (Festival Latinoamericano de Instalación de Software Libre) (2014)

El FLISOL (Festival Latinoamericano de Instalación de Software Libre) es el evento de difusión de Software Libre más grande del mundo hispanohablante. Se realiza desde el año 2005 y su principal objetivo es promover el uso del software libre, dando a conocer su filosofía, sus alcances, avances y desarrollo al público en general. La presente información es dar a conocer la localización de las principales sedes de el FLISOL (Festival Latinoamericano de Instalación de Software Libre) en territorio boliviano, evento realizado en año 2014.

## Ficha técnica

- **Capa original:** `geonode:flisol_2014_84a6919e`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_flisol_2014_84a6919e`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_flisol_2014_84a6919e)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12
- **Extensión WGS84:** `[-68.197291, -21.545643, -63.195163, -14.811688]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_flisol_2014_84a6919e/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_flisol_2014_84a6919e) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_flisol_2014_84a6919e`).
[^metadata]: Metadatos de geonode:flisol_2014_84a6919e en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_flisol_2014_84a6919e/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_flisol_2014_84a6919e/datapackage.json`).
