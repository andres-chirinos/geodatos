---
type: "Dataset"
title: "Inscripción y Certificación de Registros y Nacimiento por Sexo (0 a más años) 2017, Bolivia"
description: "Muestra la cantidad de inscripciones y certificaciones de registros y nacimientos por sexo comprendida de 0 a más años a nivel departamental. haciendo un total por sexo masculino de 92.754 y femenino de 88.596, con un total de 181.350, información obtenida de la rendición de cuentas del Órgano Elec…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/oep.Registro_Nacimiento_Oep2017"
    title: "Ítem archivado en Archive.org (oep.Registro_Nacimiento_Oep2017)"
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
      es: "Inscripción y Certificación de Registros y Nacimiento por Sexo (0 a más años) 2017, Bolivia"
    alt_label:
      - "oep:Registro_Nacimiento_Oep2017"
      - "oep.Registro_Nacimiento_Oep2017"
  distributions:
    - ref: "https://archive.org/download/oep.Registro_Nacimiento_Oep2017/oep:Registro_Nacimiento_Oep2017.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4566369
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Inscripción y Certificación de Registros y Nacimiento por Sexo (0 a más años) 2017, Bolivia

Muestra la cantidad de inscripciones y certificaciones de registros y nacimientos por sexo comprendida de 0 a más años a nivel departamental. haciendo un total por sexo masculino de 92.754 y femenino de 88.596, con un total de 181.350,  información obtenida de la rendición de cuentas del Órgano Electoral Plurinacional en base a los reportes de las direcciones departamentales, con datos a octubre de 2017

## Ficha técnica

- **Capa original:** `oep:Registro_Nacimiento_Oep2017`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`oep.Registro_Nacimiento_Oep2017`](https://archive.org/details/oep.Registro_Nacimiento_Oep2017)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (oep.Registro_Nacimiento_Oep2017) (`https://archive.org/details/oep.Registro_Nacimiento_Oep2017`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
