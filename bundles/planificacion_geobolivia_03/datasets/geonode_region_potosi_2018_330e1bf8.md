---
type: "Dataset"
title: "Asociación de Municipalidades de Potosi (AMDEPO), Bolivia (2018)"
description: "La Asociación de Municipalidades de Potosí (AMDEPO), conformada por 4 regiones y 40 municipios. Región Norte (14 Municipios: Acacio, Arampampa, Caripuyo, Chayanta, Chuquihuta, Colquechaca, Lllallagua, Ocuri, Pocoata, Ravelo, Sacaca). Región Sudoeste (11 Municipios: Colcha K, Llica, Mojinete, Porco,…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_region_potosi_2018_330e1bf8"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_region_potosi_2018_330e1bf8)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_potosi_2018_330e1bf8/metadata.json"
    title: "Metadatos de geonode:region_potosi_2018_330e1bf8 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_potosi_2018_330e1bf8/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Asociación de Municipalidades de Potosi (AMDEPO), Bolivia (2018)"
    alt_label:
      - "geonode:region_potosi_2018_330e1bf8"
      - "geodatosbolivia_planificacion_geobolivia_geonode_region_potosi_2018_330e1bf8"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_region_potosi_2018_330e1bf8/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1104705
      sha256: "7a675653b44de654780d2f5db5e422573c6116ddb44747027165c8eb19872fcf"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_region_potosi_2018_330e1bf8/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3122065
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_region_potosi_2018_330e1bf8/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 177876
      sha256: "5b6723d774914b912a117aa0fcceaeda3a5c6d927495e0467dd202e82cdf1921"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_potosi_2018_330e1bf8/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_potosi_2018_330e1bf8/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_potosi_2018_330e1bf8/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.773873, -22.906568, -64.714387, -17.807111]
---

# Asociación de Municipalidades de Potosi (AMDEPO), Bolivia (2018)

La Asociación de Municipalidades de Potosí (AMDEPO), conformada por 4 regiones y 40 municipios. Región Norte (14 Municipios: Acacio, Arampampa, Caripuyo, Chayanta, Chuquihuta, Colquechaca, Lllallagua, Ocuri, Pocoata, Ravelo, Sacaca). Región Sudoeste (11 Municipios: Colcha K, Llica, Mojinete, Porco, San Agustín, San Antonio de Esmoruco, San Pablo de Lípez, San Pedro de Quemes, Tahua, Tomave, Uyuni). Región Sud (5 Municipios: Atocha, Cotagaita, Tupiza, Villazón, Vitichi). Región Centro (10 Municipios: Belen de Urmiri, Betanzos, Caiza D, Chaqui, Ckochas, Potosí, Puna, Tacobamba, Tinquipaya, Yocalla). El obejtivo de AMDEPO es; Representar, integrar y defender los intereses institucionales, políticos, legales, económicos, de los gobiernos municipales, ante el estado y otras instituciones. Los límites municipales solo son de carácter referencial. Dato obtenido de AMDEPO a julio 2018.

## Ficha técnica

- **Capa original:** `geonode:region_potosi_2018_330e1bf8`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_region_potosi_2018_330e1bf8`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_region_potosi_2018_330e1bf8)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 41
- **Extensión WGS84:** `[-68.773873, -22.906568, -64.714387, -17.807111]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_potosi_2018_330e1bf8/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_region_potosi_2018_330e1bf8) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_region_potosi_2018_330e1bf8`).
[^metadata]: Metadatos de geonode:region_potosi_2018_330e1bf8 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_potosi_2018_330e1bf8/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_potosi_2018_330e1bf8/datapackage.json`).
