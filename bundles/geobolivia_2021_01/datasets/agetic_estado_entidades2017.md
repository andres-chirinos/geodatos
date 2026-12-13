---
type: "Dataset"
title: "Localización de Entidades del Estado Ciudad de La Paz, 2017"
description: "Localización de instituciones del Órgano Legislativo, Órgano Ejecutivo (Ministerios, Viceministerios, Entidades; Autárquicas, Descentralizadas y Empresas) y Órgano Electoral del Estado Plurinacional de Bolivia que se encuentran en la Ciudad de La Paz. Elaborado en base al “Mapa de Localización de e…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_AGETIC.estado_entidades2017"
    title: "Ítem archivado en Archive.org (geobolivia_AGETIC.estado_entidades2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv"
    title: "Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv)"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2021-04-28T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Entidades del Estado Ciudad de La Paz, 2017"
    alt_label:
      - "AGETIC:estado_entidades2017"
      - "geobolivia_AGETIC.estado_entidades2017"
  distributions:
    - ref: "https://archive.org/download/geobolivia_AGETIC.estado_entidades2017/AGETIC:estado_entidades2017.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 97359
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Localización de Entidades del Estado Ciudad de La Paz, 2017

Localización de instituciones del Órgano Legislativo, Órgano Ejecutivo (Ministerios, Viceministerios, Entidades; Autárquicas, Descentralizadas y Empresas) y Órgano Electoral del Estado Plurinacional de Bolivia que se encuentran en la Ciudad de La Paz. Elaborado en base al “Mapa de Localización de entidades del Estado Plurinacional de Bolivia, 2014” por la Agencia para el Desarrollo de la Sociedad de la Información (ADSIB) y GeoBolivia, actualizado por la Agencia de Gobierno Electrónico y Tecnologías de Información y Comunicación (AGETIC) hasta el 4 de octubre de 2017.

## Ficha técnica

- **Capa original:** `AGETIC:estado_entidades2017`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_AGETIC.estado_entidades2017`](https://archive.org/details/geobolivia_AGETIC.estado_entidades2017)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_AGETIC.estado_entidades2017) (`https://archive.org/details/geobolivia_AGETIC.estado_entidades2017`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
