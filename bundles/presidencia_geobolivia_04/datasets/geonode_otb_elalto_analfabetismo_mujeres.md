---
type: "Dataset"
title: "Mapa del indice de analfabetismo de la población femenina de la Ciudad de El Alto por OTB's"
description: "Este mapa presenta información de la distribución geográfica del promedio de la tasa de analfabetismo de las mujeres que es del 13.1%, la mayoría de las OTBs presentan entre el 10 y 25%, existiendo también lugares como Ciudad Satélite y algunas urbanizaciones al sur del aeropuerto que presentan una…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_analfabetismo_mujeres"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_analfabetismo_mujeres)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_analfabetismo_mujeres/metadata.json"
    title: "Metadatos de geonode:otb_elalto_analfabetismo_mujeres en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_analfabetismo_mujeres/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa del indice de analfabetismo de la población femenina de la Ciudad de El Alto por OTB's"
    alt_label:
      - "geonode:otb_elalto_analfabetismo_mujeres"
      - "geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_analfabetismo_mujeres"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_analfabetismo_mujeres/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 176210
      sha256: "c9583ba2b806abd76b674a65bc9773053e2238c53ed72c8e5aa22ef234ae5574"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_analfabetismo_mujeres/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 870098
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_analfabetismo_mujeres/dataset.pmtiles"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_analfabetismo_mujeres/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_analfabetismo_mujeres/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_analfabetismo_mujeres/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.289177, -16.633429, -68.145406, -16.382223]
---

# Mapa del indice de analfabetismo de la población femenina de la Ciudad de El Alto por OTB's

Este mapa presenta información de la distribución geográfica del promedio de la tasa de analfabetismo de las mujeres que es del 13.1%, la mayoría de las OTBs presentan entre el 10 y 25%, existiendo también lugares como Ciudad Satélite y algunas urbanizaciones al sur del aeropuerto que presentan una tasa muy baja; la zona oeste y norte (distrito 4 y 7) presentan valores mayores a los 33%, por Organizaciones Territoriales de Base - OTB, de la Ciudad de El Alto, elaborado en el estudio "El Alto Desde una Perspectiva Poblacional", desarrollado con datos del Censo de Población y Vivienda 2001, por la Secretaria Técnica del consejo de Población para el Desarrollo Sostenible - CODEPO, en el año 2005 a escala 1:250000.

## Ficha técnica

- **Capa original:** `geonode:otb_elalto_analfabetismo_mujeres`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_analfabetismo_mujeres`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_analfabetismo_mujeres)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 507
- **Extensión WGS84:** `[-68.289177, -16.633429, -68.145406, -16.382223]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_analfabetismo_mujeres/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_analfabetismo_mujeres) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_otb_elalto_analfabetismo_mujeres`).
[^metadata]: Metadatos de geonode:otb_elalto_analfabetismo_mujeres en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_analfabetismo_mujeres/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_otb_elalto_analfabetismo_mujeres/datapackage.json`).
