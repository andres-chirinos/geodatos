---
type: "Dataset"
title: "Localización Contenedores de Basura Ciudad de La Paz, Bolivia 2020"
description: "muestra la localización de los contenedores de basura ubicadas en la ciudad de Nuestra Señora de La Paz, distribuidos en los macrodistritos al servicio de la población paceña. Información obtenida del Gobierno Autónomo Municipal de La Paz a noviembre 2020."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.Basura_Contenedor_Lpz"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.Basura_Contenedor_Lpz)"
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
      es: "Localización Contenedores de Basura Ciudad de La Paz, Bolivia 2020"
    alt_label:
      - "GobMunicipal:Basura_Contenedor_Lpz"
      - "geobolivia_GobMunicipal.Basura_Contenedor_Lpz"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.Basura_Contenedor_Lpz/GobMunicipal:Basura_Contenedor_Lpz.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 338233
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Localización Contenedores de Basura Ciudad de La Paz, Bolivia 2020

muestra la localización de los contenedores de basura ubicadas en la ciudad de Nuestra Señora de La Paz, distribuidos en los macrodistritos al servicio de la población paceña. Información obtenida del Gobierno Autónomo Municipal de La Paz a noviembre 2020.

## Ficha técnica

- **Capa original:** `GobMunicipal:Basura_Contenedor_Lpz`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.Basura_Contenedor_Lpz`](https://archive.org/details/geobolivia_GobMunicipal.Basura_Contenedor_Lpz)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.Basura_Contenedor_Lpz) (`https://archive.org/details/geobolivia_GobMunicipal.Basura_Contenedor_Lpz`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
