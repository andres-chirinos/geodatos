---
type: "Dataset"
title: "Mapa de analfabetismo de la población de 45 años y más de edad de la Ciudad de El Alto por OTB's_ 2005"
description: "Este mapa presenta la distribución geográfica de la tasa de analfabetismo de la población de 45 años y mas, mostrando un valor muy alto, pues casi 1 persona de cada 4 no fue a la escuela, este efecto es debido a la migración de los mineros en los años 80, 85. la segunda y tercera generación, por el…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_analfabetismo_mas45"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_analfabetismo_mas45)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_analfabetismo_mas45/metadata.json"
    title: "Metadatos de geonode:otb_elalto_analfabetismo_mas45 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_analfabetismo_mas45/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de analfabetismo de la población de 45 años y más de edad de la Ciudad de El Alto por OTB's_ 2005"
    alt_label:
      - "geonode:otb_elalto_analfabetismo_mas45"
      - "geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_analfabetismo_mas45"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_analfabetismo_mas45/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 176176
      sha256: "7007540a9da589a0d636f57ad6524fe3b2c7b87f5debb91ca089d73e7104cc97"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_analfabetismo_mas45/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 868070
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_analfabetismo_mas45/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 120329
      sha256: "6c2807929d95bc01fbf7facd07cf44724790cca41477c23459e17d5528fc1d87"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_analfabetismo_mas45/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_analfabetismo_mas45/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_analfabetismo_mas45/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.289177, -16.633429, -68.145406, -16.382223]
---

# Mapa de analfabetismo de la población de 45 años y más de edad de la Ciudad de El Alto por OTB's_ 2005

Este mapa presenta la distribución geográfica de la tasa de analfabetismo de la población de 45 años y mas, mostrando un valor muy alto, pues casi 1 persona de cada 4 no fue a la escuela, este efecto es debido a la migración de los mineros en los años 80, 85. la segunda y tercera generación, por el contrario tuvo la posibilidad de iniciar un ciclo educativo. Por Organizaciones Territoriales de Base - OTB, de la Ciudad de El Alto, elaborado en el estudio "El Alto Desde una Perspectiva Poblacional", desarrollado con datos del Censo de Población y Vivienda 2001, por la Secretaria Técnica del consejo de Población para el Desarrollo Sostenible - CODEPO, en el año 2005, a escala 1:25000.

## Ficha técnica

- **Capa original:** `geonode:otb_elalto_analfabetismo_mas45`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_analfabetismo_mas45`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_analfabetismo_mas45)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 507
- **Extensión WGS84:** `[-68.289177, -16.633429, -68.145406, -16.382223]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_analfabetismo_mas45/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_analfabetismo_mas45) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_analfabetismo_mas45`).
[^metadata]: Metadatos de geonode:otb_elalto_analfabetismo_mas45 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_analfabetismo_mas45/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_analfabetismo_mas45/datapackage.json`).
