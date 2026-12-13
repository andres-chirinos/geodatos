---
type: "Dataset"
title: "Catastro pecuario SENASAG La Paz - Bolivia"
description: "En el mapa se identifican las unidades productivas por comunidad que cuentan con catastro pecuario, información que centraliza todos los datos relacionados a la producción animal, representaciones de productores locales y de las provincias dedicadas a la crianza de ganado ovino, porcino, caprino, e…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_catastropecuariolapaz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_catastropecuariolapaz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_catastropecuariolapaz/metadata.json"
    title: "Metadatos de geonode:catastropecuariolapaz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_catastropecuariolapaz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Catastro pecuario SENASAG La Paz - Bolivia"
    alt_label:
      - "geonode:catastropecuariolapaz"
      - "geodatosbolivia_presidencia_geobolivia_geonode_catastropecuariolapaz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_catastropecuariolapaz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 60724
      sha256: "1717da9e636237147e6b3bc69712cc9fe9996160da8eb1a20634c7aff53bdb89"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_catastropecuariolapaz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2081391
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_catastropecuariolapaz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 30927
      sha256: "58a08d7fa000a110ef9173ea48361a92420420cd2aaaee2e3ea42f74b65d0c38"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_catastropecuariolapaz/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_catastropecuariolapaz/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_catastropecuariolapaz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.55593, -17.45063, -67.06685, -14.78365]
---

# Catastro pecuario SENASAG La Paz - Bolivia

En el mapa se identifican las unidades productivas por comunidad que cuentan con catastro pecuario, información que centraliza todos los datos relacionados a la producción animal, representaciones de productores locales y de las provincias dedicadas a la crianza de ganado ovino, porcino, caprino, equino o productores de alimento vegetal para fines de planificación y toma de decisiones de parte de las autoridades Sanitarias del servicio oficial así como otras instituciones. Elaborado por SENASAG regional La Paz en el año 2012.

## Ficha técnica

- **Capa original:** `geonode:catastropecuariolapaz`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_catastropecuariolapaz`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_catastropecuariolapaz)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1443
- **Extensión WGS84:** `[-69.55593, -17.45063, -67.06685, -14.78365]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_catastropecuariolapaz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_catastropecuariolapaz) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_catastropecuariolapaz`).
[^metadata]: Metadatos de geonode:catastropecuariolapaz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_catastropecuariolapaz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_catastropecuariolapaz/datapackage.json`).
