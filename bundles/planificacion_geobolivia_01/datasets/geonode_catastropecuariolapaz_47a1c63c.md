---
type: "Dataset"
title: "Catastro pecuario SENASAG La Paz - Bolivia"
description: "Información geoespacial donde se identifican las unidades productivas por comunidad que cuentan con catastro pecuario, información que centraliza todos los datos relacionados a la producción animal, representaciones de productores locales y de las provincias dedicadas a la crianza de ganado ovino,…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_catastropecuariolapaz_47a1c63c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_catastropecuariolapaz_47a1c63c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_catastropecuariolapaz_47a1c63c/metadata.json"
    title: "Metadatos de geonode:catastropecuariolapaz_47a1c63c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_catastropecuariolapaz_47a1c63c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Catastro pecuario SENASAG La Paz - Bolivia"
    alt_label:
      - "geonode:catastropecuariolapaz_47a1c63c"
      - "geodatosbolivia_planificacion_geobolivia_geonode_catastropecuariolapaz_47a1c63c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_catastropecuariolapaz_47a1c63c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 54751
      sha256: "bf0283b80ba10422454d48722cbb2ef227ff0e43d7ebfa7175035cd1a2cab196"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_catastropecuariolapaz_47a1c63c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2103372
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_catastropecuariolapaz_47a1c63c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 30909
      sha256: "7ccfcfcb9e3c4c84cd1b66c6eecb91e7073ae261975817b97d9ea53d757ff6c7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_catastropecuariolapaz_47a1c63c/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_catastropecuariolapaz_47a1c63c/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_catastropecuariolapaz_47a1c63c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.55593, -17.45063, -67.06685, -14.78365]
---

# Catastro pecuario SENASAG La Paz - Bolivia

Información geoespacial donde se identifican las unidades productivas por comunidad que cuentan con catastro pecuario, información que centraliza todos los datos relacionados a la producción animal, representaciones de productores locales y de las provincias dedicadas a la crianza de ganado ovino, porcino, caprino, equino o productores de alimento vegetal para fines de planificación y toma de decisiones de parte de las autoridades Sanitarias del servicio oficial así como otras instituciones. Elaborado por SENASAG regional La Paz en el año 2012.

## Ficha técnica

- **Capa original:** `geonode:catastropecuariolapaz_47a1c63c`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_catastropecuariolapaz_47a1c63c`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_catastropecuariolapaz_47a1c63c)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1443
- **Extensión WGS84:** `[-69.55593, -17.45063, -67.06685, -14.78365]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_catastropecuariolapaz_47a1c63c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_catastropecuariolapaz_47a1c63c) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_catastropecuariolapaz_47a1c63c`).
[^metadata]: Metadatos de geonode:catastropecuariolapaz_47a1c63c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_catastropecuariolapaz_47a1c63c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_catastropecuariolapaz_47a1c63c/datapackage.json`).
